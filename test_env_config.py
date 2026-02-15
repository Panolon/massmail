# Test environment configuration

from decouple import config, Csv

print("🔍 Testing Environment Configuration")
print("=" * 50)

try:
    # Test SECRET_KEY
    secret_key = config('SECRET_KEY', default='test-default')
    print(f"✅ SECRET_KEY loaded: {len(secret_key)} characters")
    
    # Test DEBUG
    debug = config('DEBUG', default=True, cast=bool)
    print(f"✅ DEBUG: {debug}")
    
    # Test ALLOWED_HOSTS
    allowed_hosts = config('ALLOWED_HOSTS', default='*', cast=Csv())
    print(f"✅ ALLOWED_HOSTS: {allowed_hosts}")
    
    print("\n" + "=" * 50)
    print("✅ All environment variables loaded successfully!")
    print("\n💡 Notes:")
    print("   - If no .env file exists, defaults are used")
    print("   - Create .env from .env.example for customization")
    print("   - Run: cp .env.example .env")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\n💡 Fix:")
    print("   pip install python-decouple")
