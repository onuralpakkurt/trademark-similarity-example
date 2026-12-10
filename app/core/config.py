from pydantic_settings import BaseSettings,SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file =".env",extra="ignore") #env file okur gerekli olanı alır ekstralar ignorelanır
    database_url : str
    

settings = Settings() # type: ignore
    

