
// 4. Unified error handling middleware

import { Request, Response, NextFunction } from 'express';
import { TransformedError } from './base_http_client';
import { LoggerService } from './logger_service';

class ErrorHandlingMiddleware {
    private logger: LoggerService;

    constructor(logger: LoggerService) {
        this.logger = logger;
    }

    public getHandler() {
        return (err: Error | TransformedError, req: Request, res: Response, next: NextFunction) => {
            this.logger.error(`Unhandled error: ${err.message}`, err);

            if (err instanceof TransformedError) {
                return res.status(err.statusCode || 500).json({
                    message: err.message,
                    // Optionally include more details in development/debug mode
                    ...(process.env.NODE_ENV === 'development' && { originalError: err.originalError }),
                });
            } else if (err instanceof Error) {
                return res.status(500).json({
                    message: 'An unexpected server error occurred.',
                    ...(process.env.NODE_ENV === 'development' && { error: err.message, stack: err.stack }),
                });
            } else {
                // Fallback for non-Error objects
                return res.status(500).json({
                    message: 'An unknown error occurred.',
                });
            }
        };
    }
}

export { ErrorHandlingMiddleware };
