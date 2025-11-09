
import { BaseHttpClient } from './base_http_client';

// 2. Individual service classes for each API extending the base client
//    This is an example service.

interface ExampleData {
    id: number;
    name: string;
    value: string;
}

class ExampleService extends BaseHttpClient {
    constructor() {
        super('https://api.example.com'); // Replace with actual base URL for this service
    }

    public async getExampleData(id: number): Promise<ExampleData> {
        try {
            const response = await this.get<ExampleData>(`/data/${id}`);
            return response.data;
        } catch (error: any) {
            // The error is already transformed by BaseHttpClient's interceptor
            console.error('Error fetching example data:', error.message);
            throw error;
        }
    }

    public async createExampleData(data: Omit<ExampleData, 'id'>): Promise<ExampleData> {
        try {
            const response = await this.post<ExampleData>('/data', data);
            return response.data;
        } catch (error: any) {
            console.error('Error creating example data:', error.message);
            throw error;
        }
    }
}

export { ExampleService, ExampleData };
