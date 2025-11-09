
// 6. Type definitions file with all API interfaces

// Example types for a generic API response
export interface ApiResponse<T> {
    success: boolean;
    data?: T;
    message?: string;
    statusCode?: number;
}

// Example type for a user object
export interface User {
    id: string;
    username: string;
    email: string;
    createdAt: Date;
    updatedAt: Date;
}

// Example type for a product object
export interface Product {
    id: string;
    name: string;
    description: string;
    price: number;
    currency: string;
    stock: number;
}

// Example type for an order object
export interface Order {
    id: string;
    userId: string;
    products: { productId: string; quantity: number; price: number }[];
    totalAmount: number;
    status: 'pending' | 'completed' | 'cancelled';
    createdAt: Date;
    updatedAt: Date;
}

// You would add more specific types here as you define your API interfaces
// For instance, types for request bodies, response data, query parameters, etc.

// Example of a request body type
export interface CreateProductRequest {
    name: string;
    description: string;
    price: number;
    currency: string;
    stock: number;
}

// Example of a response data type
export interface GetProductResponse {
    product: Product;
}

// Re-exporting types from other files for a unified type definition file if desired
export { TransformedError, RetryConfig, RateLimitConfig } from './base_http_client';
export { WebhookPayload, WebhookConfig } from './webhook_handler_service';
export { LogLevel } from './logger_service';
