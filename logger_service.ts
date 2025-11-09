

// 5. Logger service for API requests/responses

enum LogLevel {
    DEBUG = 'DEBUG',
    INFO = 'INFO',
    WARN = 'WARN',
    ERROR = 'ERROR',
}

class LoggerService {
    private logLevel: LogLevel;

    constructor(logLevel: LogLevel = LogLevel.INFO) {
        this.logLevel = logLevel;
    }

    private log(level: LogLevel, message: string, data?: any): void {
        if (this.shouldLog(level)) {
            const timestamp = new Date().toISOString();
            let logMessage = `[${timestamp}] [${level}] ${message}`;
            if (data) {
                logMessage += ` - Data: ${JSON.stringify(data)}`;
            }
            console.log(logMessage);
            // In a real application, you might send logs to a file, a logging service (e.g., Sentry, DataDog), etc.
        }
    }

    private shouldLog(level: LogLevel): boolean {
        const levels = [LogLevel.DEBUG, LogLevel.INFO, LogLevel.WARN, LogLevel.ERROR];
        return levels.indexOf(level) >= levels.indexOf(this.logLevel);
    }

    public debug(message: string, data?: any): void {
        this.log(LogLevel.DEBUG, message, data);
    }

    public info(message: string, data?: any): void {
        this.log(LogLevel.INFO, message, data);
    }

    public warn(message: string, data?: any): void {
        this.log(LogLevel.WARN, message, data);
    }

    public error(message: string, error?: any, data?: any): void {
        let errorMessage = message;
        if (error instanceof Error) {
            errorMessage += ` - Error: ${error.message}`;
            if (error.stack) {
                errorMessage += `\nStack: ${error.stack}`;
            }
        } else if (typeof error === 'string') {
            errorMessage += ` - Error: ${error}`;
        }
        this.log(LogLevel.ERROR, errorMessage, data);
    }

    public setLogLevel(level: LogLevel): void {
        this.logLevel = level;
    }
}

export { LoggerService, LogLevel };
