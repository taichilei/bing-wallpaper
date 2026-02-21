from dataclasses import dataclass, asdict
from typing import Optional, List, Any
from datetime import datetime


@dataclass
class Geometry:
    type: str = "Point"
    coordinates: Optional[List[float]] = None

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class LocationProperties:
    name: Optional[str] = None
    raw_text: Optional[str] = None
    country: Optional[str] = None
    country_code: Optional[str] = None
    province: Optional[str] = None
    province_code: Optional[str] = None
    city: Optional[str] = None
    parsed: bool = False

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Location:
    type: str = "Feature"
    geometry: Optional[Geometry] = None
    properties: Optional[LocationProperties] = None

    def to_dict(self) -> dict:
        return {
            "type": self.type,
            "geometry": self.geometry.to_dict() if self.geometry else None,
            "properties": self.properties.to_dict() if self.properties else None
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Location":
        geometry = None
        if data.get("geometry"):
            geometry = Geometry(**data["geometry"])

        properties = None
        if data.get("properties"):
            properties = LocationProperties(**data["properties"])

        return cls(
            type=data.get("type", "Feature"),
            geometry=geometry,
            properties=properties
        )


@dataclass
class Wallpaper:
    date: str
    title: str
    description: str
    image_url: str
    copyright: str
    local_path: Optional[str] = None
    location: Optional[Location] = None
    created_at: Optional[str] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()

    def to_dict(self) -> dict:
        data = asdict(self)
        if self.location:
            data["location"] = self.location.to_dict()
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Wallpaper":
        location = None
        if data.get("location"):
            location = Location.from_dict(data["location"])

        return cls(
            date=data["date"],
            title=data["title"],
            description=data["description"],
            image_url=data["image_url"],
            copyright=data["copyright"],
            local_path=data.get("local_path"),
            location=location,
            created_at=data.get("created_at")
        )
