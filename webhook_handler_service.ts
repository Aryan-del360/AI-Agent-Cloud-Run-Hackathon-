
// 3. Webhook handler service to process incoming webhooks from all platforms

import express, { Request, Response, NextFunction } from 'express';
import crypto from 'crypto';
import { LoggerService } from './logger_service'; // Assuming a logger service exists

interface WebhookPayload {
    // Define a generic structure for webhook payloads
    // This will likely need to be more specific based on the platforms
    eventType: string;
    data: any;
    [key: string]: any;
}

interface WebhookConfig {
    secret?: string; // Secret for signature verification
    platform: string; // e.g., 'stripe', 'shopify', 'github'
    // Add more platform-specific configurations
}

class WebhookHandlerService {
    private app: express.Application;
    private logger: LoggerService;
    private webhookConfigs: Map<string, WebhookConfig> = new Map(); // Map platform to its config

    constructor(logger: LoggerService) {
        this.app = express();
        this.logger = logger;
        this.app.use(express.json({
            verify: (req: Request, res: Response, buf: Buffer) => {
                // Store raw body for signature verification
                (req as any).rawBody = buf.toString();
            }
        }));
    }

    public registerWebhookEndpoint(path: string, config: WebhookConfig, handler: (payload: WebhookPayload, req: Request) => Promise<void>): void {
        this.webhookConfigs.set(config.platform, config);

        this.app.post(path, async (req: Request, res: Response, next: NextFunction) => {
            try {
                this.logger.info(`Received webhook for platform: ${config.platform}`);
                this.logger.debug(`Webhook raw body: ${(req as any).rawBody}`);
                this.logger.debug(`Webhook headers: ${JSON.stringify(req.headers)}`);

                if (config.secret) {
                    this.verifySignature(req, config.platform, config.secret);
                }

                const payload: WebhookPayload = req.body;
                await handler(payload, req);
                res.status(200).send('Webhook received and processed');
            } catch (error: any) {
                this.logger.error(`Error processing webhook for platform ${config.platform}: ${error.message}`, error);
                res.status(400).send(`Webhook processing failed: ${error.message}`);
            }
        });
        this.logger.info(`Webhook endpoint registered for ${config.platform} at ${path}`);
    }

    private verifySignature(req: Request, platform: string, secret: string): void {
        // This is a placeholder for signature verification.
        // Actual implementation will vary greatly by platform (e.g., Stripe, Shopify, GitHub).
        // Example for a generic HMAC-SHA256 signature:
        const signature = req.headers['x-hub-signature'] || req.headers['x-shopify-hmac-sha256'] || req.headers['stripe-signature'];
        if (!signature) {
            throw new Error(`Webhook signature header missing for ${platform}`);
        }

        const hmac = crypto.createHmac('sha256', secret);
        const digest = Buffer.from('sha256=' + hmac.update((req as any).rawBody).digest('hex'), 'utf8');
        const checksum = Buffer.from(signature as string, 'utf8');

        if (!crypto.timingSafeEqual(digest, checksum)) {
            throw new Error(`Webhook signature verification failed for ${platform}`);
        }
        this.logger.info(`Webhook signature verified for ${platform}`);
    }

    public start(port: number): void {
        this.app.listen(port, () => {
            this.logger.info(`Webhook handler service listening on port ${port}`);
        });
    }
}

export { WebhookHandlerService, WebhookPayload, WebhookConfig };
