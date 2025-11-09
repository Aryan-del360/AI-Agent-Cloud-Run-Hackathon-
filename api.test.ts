
// 7. API testing suite with mock responses

import { BaseHttpClient } from './base_http_client';
import { ExampleService, ExampleData } from './example_service';
import axios from 'axios';

// Mock axios to control HTTP responses
jest.mock('axios');
const mockedAxios = axios as jest.Mocked<typeof axios>;

describe('BaseHttpClient', () => {
    let client: BaseHttpClient;

    beforeEach(() => {
        client = new BaseHttpClient('http://test.com');
        mockedAxios.get.mockClear();
        mockedAxios.post.mockClear();
        // Reset retry config for each test
        client.setRetryConfig({ retries: 3, delay: 10 });
    });

    it('should make a GET request successfully', async () => {
        const mockResponse = { data: { message: 'Success' }, status: 200, statusText: 'OK', headers: {}, config: {} };
        mockedAxios.get.mockResolvedValue(mockResponse);

        const response = await client.get('/data');
        expect(response.data).toEqual({ message: 'Success' });
        expect(mockedAxios.get).toHaveBeenCalledWith('http://test.com/data', undefined);
    });

    it('should retry on network error', async () => {
        mockedAxios.get
            .mockRejectedValueOnce(new Error('Network Error'))
            .mockRejectedValueOnce(new Error('Network Error'))
            .mockResolvedValueOnce({ data: { message: 'Success after retry' } });

        const response = await client.get('/data');
        expect(response.data).toEqual({ message: 'Success after retry' });
        expect(mockedAxios.get).toHaveBeenCalledTimes(3); // Initial call + 2 retries
    });

    it('should transform error correctly', async () => {
        const mockError = {
            response: { status: 404, data: { message: 'Not Found' } },
            isAxiosError: true,
            message: 'Request failed with status code 404',
            name: 'AxiosError',
            config: {},
            toJSON: () => ({})
        };
        mockedAxios.get.mockRejectedValue(mockError);

        await expect(client.get('/nonexistent')).rejects.toEqual({
            message: 'Not Found',
            statusCode: 404,
            originalError: expect.any(Object),
        });
    });

    it('should apply rate limiting', async () => {
        client.setRateLimitConfig({ maxRequests: 1, periodMs: 100 });
        mockedAxios.get.mockResolvedValue({ data: {}, status: 200 });

        const startTime = Date.now();
        await client.get('/data/1');
        await client.get('/data/2');
        const endTime = Date.now();

        // Expect at least 100ms delay due to rate limiting
        expect(endTime - startTime).toBeGreaterThanOrEqual(100);
        expect(mockedAxios.get).toHaveBeenCalledTimes(2);
    });
});

describe('ExampleService', () => {
    let service: ExampleService;

    beforeEach(() => {
        service = new ExampleService();
        mockedAxios.get.mockClear();
        mockedAxios.post.mockClear();
    });

    it('should fetch example data', async () => {
        const mockData: ExampleData = { id: 1, name: 'Test', value: 'Value' };
        mockedAxios.get.mockResolvedValue({ data: mockData, status: 200 });

        const data = await service.getExampleData(1);
        expect(data).toEqual(mockData);
        expect(mockedAxios.get).toHaveBeenCalledWith('https://api.example.com/data/1', undefined);
    });

    it('should create example data', async () => {
        const newData = { name: 'New Item', value: 'New Value' };
        const createdData: ExampleData = { id: 2, ...newData };
        mockedAxios.post.mockResolvedValue({ data: createdData, status: 201 });

        const data = await service.createExampleData(newData);
        expect(data).toEqual(createdData);
        expect(mockedAxios.post).toHaveBeenCalledWith('https://api.example.com/data', newData, undefined);
    });
});
