from pydantic import BaseModel, Field


class GeoCoordinates(BaseModel):
    """Level 5: Geographic coordinates."""

    lat: float = Field(description="Latitude coordinate")
    lon: float = Field(description="Longitude coordinate")


class Address(BaseModel):
    """Level 4: Physical address."""

    street: str = Field(description="Street address")
    city: str = Field(description="City name")
    country: str = Field(description="Country name")
    geo: GeoCoordinates = Field(description="Coordinates object")


class ContactInfo(BaseModel):
    """Level 3: Manager contact details."""

    email: str = Field(description="Corporate email")
    phone: str = Field(description="Direct phone number")
    address: Address = Field(description="Physical address object")


class Manager(BaseModel):
    """Level 2: Department manager."""

    name: str = Field(description="Manager full name")
    title: str = Field(description="Executive title")
    contact: ContactInfo = Field(description="Contact info object")


class Department(BaseModel):
    """Level 1: Corporate department."""

    name: str = Field(description="Department name")
    budget: float = Field(description="Annual allocated budget in USD")
    manager: Manager = Field(description="Department manager object")


class Company(BaseModel):
    """Root Level: Company document model."""

    company_name: str = Field(description="Legal entity name")
    department: Department = Field(description="Department object")
