
import axios, { AxiosInstance, AxiosRequestConfig, AxiosResponse, AxiosError } from 'axios';

// 1. Base HTTP client using axios with:
//    - Request/response interceptors
//    - Retry logic
//    - Rate limiting (basic implementation)
//    - Timeout handling
//    - Error transformation

interface RetryConfig {
    retries: number;
    delay: number;
    // Add more retry-specific configurations if needed
}

interface RateLimitConfig {
    maxRequests: number;
    periodMs: number;
}

interface TransformedError {
    message: string;
    statusCode?: number;
    originalError?: AxiosError;
    // Add more custom error properties as needed
}

class BaseHttpClient {
    protected readonly instance: AxiosInstance;
    private retryConfig: RetryConfig = { retries: 3, delay: 1000 }; // Default retry config
    private rateLimitConfig: RateLimitConfig = { maxRequests: 10, periodMs: 1000 }; // Default rate limit config
    private requestQueue: (() => Promise<any>)[] = [];
    private lastRequestTime: number = 0;
    private requestCount: number = 0;

    constructor(baseURL: string, timeout: number = 10000) {
        this.instance = axios.create({
            baseURL,
            timeout,
            headers: {
                'Content-Type': 'application/json',
            },
        });

        this.initializeRequestInterceptor();
        this.initializeResponseInterceptor();
    }

    public setRetryConfig(config: RetryConfig): void {
        this.retryConfig = { ...this.retryConfig, ...config };
    }

    public setRateLimitConfig(config: RateLimitConfig): void {
        this.rateLimitConfig = { ...this.rateLimitConfig, ...config };
    }

    private initializeRequestInterceptor(): void {
        this.instance.interceptors.request.use(
            async (config) => {
                await this.applyRateLimiting();
                // Add any other request-specific logic here (e.g., auth tokens)
                return config;
            },
            (error) => {
                return Promise.reject(this.transformError(error));
            }
        );
    }

    private initializeResponseInterceptor(): void {
        this.instance.interceptors.response.use(
            (response) => {
                return response;
            },
            async (error) => {
                const { config, response } = error;
                if (!response && config && config.retriesLeft === undefined) {
                    // This is the first attempt, initialize retriesLeft
                    config.retriesLeft = this.retryConfig.retries;
                }

                if (config && config.retriesLeft > 0) {
                    config.retriesLeft--;
                    const delay = new Promise((resolve) =>
                        setTimeout(resolve, this.retryConfig.delay)
                    );
                    await delay;
                    return this.instance(config);
                }

                return Promise.reject(this.transformError(error));
            }
        );
    }

    private async applyRateLimiting(): Promise<void> {
        const now = Date.now();
        const timeSinceLastPeriod = now - this.lastRequestTime;

        if (timeSinceLastPeriod > this.rateLimitConfig.periodMs) {
            this.requestCount = 0;
            this.lastRequestTime = now;
        }

        this.requestCount++;

        if (this.requestCount > this.rateLimitConfig.maxRequests) {
            const timeToWait = this.rateLimitConfig.periodMs - timeSinceLastPeriod;
            if (timeToWait > 0) {
                await new Promise((resolve) => setTimeout(resolve, timeToWait));
                this.lastRequestTime = Date.now();
                this.requestCount = 1; // Reset count after waiting
            }
        }
    }

    protected transformError(error: AxiosError): TransformedError {
        const transformedError: TransformedError = {
            message: 'An unexpected error occurred.',
            originalError: error,
        };

        if (error.response) {
            transformedError.statusCode = error.response.status;
            if (error.response.data && typeof error.response.data === 'object' && 'message' in error.response.data) {
                transformedError.message = (error.response.data as any).message;
            } else {
                transformedError.message = `Request failed with status code ${error.response.status}`;
            }
        } else if (error.request) {
            transformedError.message = 'No response received from server.';
        } else {
            transformedError.message = error.message;
        }
        return transformedError;
    }

    public get<T>(url: string, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
        return this.instance.get<T>(url, config);
    }

    public post<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
        return this.instance.post<T>(url, data, config);
    }

    public put<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
        return this.instance.put<T>(url, data, config);
    }

    public delete<T>(url: string, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
        return this.instance.delete<T>(url, config);
    }

    public patch<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
        return this.instance.patch<T>(url, data, config);
    }
}

export { BaseHttpClient, TransformedError, RetryConfig, RateLimitConfig };
