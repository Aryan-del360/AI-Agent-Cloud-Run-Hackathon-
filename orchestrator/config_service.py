from pydantic import Field, EmailStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Config(BaseSettings):
    # WhatsApp Business API
    WHATSAPP_ACCESS_TOKEN: str = Field(..., description="Access token for WhatsApp Business API")
    WHATSAPP_PHONE_NUMBER_ID: str = Field(..., description="Phone number ID for WhatsApp Business API")
    WHATSAPP_BUSINESS_ACCOUNT_ID: str = Field(..., description="Business account ID for WhatsApp Business API")
    WHATSAPP_WEBHOOK_VERIFY_TOKEN: str = Field(..., description="Webhook verify token for WhatsApp Business API")
    WHATSAPP_WEBHOOK_SECRET: str = Field(..., description="Webhook secret for WhatsApp Business API")

    # ShipRocket API
    SHIPROCKET_EMAIL: EmailStr = Field(..., description="Email for ShipRocket API")
    SHIPROCKET_PASSWORD: str = Field(..., description="Password for ShipRocket API")
    SHIPROCKET_BASE_URL: str = Field(..., description="Base URL for ShipRocket API")

    # Delhivery API
    DELHIVERY_API_TOKEN: str = Field(..., description="API token for Delhivery")
    DELHIVERY_BASE_URL: str = Field(..., description="Base URL for Delhivery API")

    # Stripe API
    STRIPE_SECRET_KEY: str = Field(..., description="Secret key for Stripe API")
    STRIPE_PUBLISHABLE_KEY: str = Field(..., description="Publishable key for Stripe API")
    STRIPE_WEBHOOK_SECRET: str = Field(..., description="Webhook secret for Stripe API")

    # Razorpay API
    RAZORPAY_KEY_ID: str = Field(..., description="Key ID for Razorpay API")
    RAZORPAY_KEY_SECRET: str = Field(..., description="Key secret for Razorpay API")
    RAZORPAY_WEBHOOK_SECRET: str = Field(..., description="Webhook secret for Razorpay API")

    # Environment
    NODE_ENV: str = Field("development", description="Node environment")

    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

@lru_cache()
def get_config():
    return Config()

