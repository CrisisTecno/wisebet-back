from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
from bson import ObjectId

# Sub-modelos
class Titles(BaseModel):
    primary: str
    secondary: str

class Header(BaseModel):
    welcomeMessage: str
    titles: Titles

class Feature(BaseModel):
    label: str
    description: str
    order: int

class TimeStart(BaseModel):
    hours: int
    minutes: int
    seconds: int

class MainBet(BaseModel):
    id: str
    title: str
    subtitle: str
    timeStart: TimeStart
    tags: List[str]
    bonus: str
    rakeback: str
    earnings: str
    features: List[str]
    infoText: str
    image: str
    buyIn: str
    prize: str

class Community(BaseModel):
    title: str
    cardText: str
    affiliateText: str
    advantages: List[str]

class Club(BaseModel):
    id: int
    title: str
    description: str
    imageSrc: str
    active: bool

class News(BaseModel):
    id: int
    title: str
    description: str
    category: str
    date: str
    isNew: bool
    order: int

class Event(BaseModel):
    id: str
    title: str
    subtitle: str
    timeStart: TimeStart
    tags: List[str]
    bonus: str
    rakeback: str
    earnings: str
    features: List[str]
    infoText: str
    buyIn: str
    prize: str
    active: bool
    order: int

class Location(BaseModel):
    city: str
    country: str

class Contact(BaseModel):
    text: str
    phone: str
    email: str
    schedule: str
    address: str
    location: Location

# Documento principal
class SiteContent(BaseModel):
    header: Header
    features: List[Feature]
    mainBet: MainBet
    community: Community
    clubs: List[Club]
    news: List[News]
    events: List[Event]
    contact: Contact

# Modelos para operaciones parciales
class UpdateHeaderRequest(BaseModel):
    welcomeMessage: Optional[str] = None
    primaryTitle: Optional[str] = None
    secondaryTitle: Optional[str] = None

class FeatureOperation(BaseModel):
    action: str  # "add", "update", "delete"
    label: Optional[str] = None
    description: Optional[str] = None
    order: Optional[int] = None
    new_label: Optional[str] = None  # para identificar feature a actualizar

class ClubOperation(BaseModel):
    action: str  # "add", "update", "delete"
    id: Optional[int] = None
    title: Optional[str] = None
    description: Optional[str] = None
    imageSrc: Optional[str] = None
    active: Optional[bool] = True

class NewsOperation(BaseModel):
    action: str  # "add", "update", "delete"
    id: Optional[int] = None
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    date: Optional[str] = None
    isNew: Optional[bool] = False
    order: Optional[int] = None

class EventOperation(BaseModel):
    action: str  # "add", "update", "delete"
    id: Optional[str] = None
    title: Optional[str] = None
    subtitle: Optional[str] = None
    timeStart: Optional[TimeStart] = None
    tags: Optional[List[str]] = None
    bonus: Optional[str] = None
    rakeback: Optional[str] = None
    earnings: Optional[str] = None
    features: Optional[List[str]] = None
    infoText: Optional[str] = None
    buyIn: Optional[str] = None
    prize: Optional[str] = None
    active: Optional[bool] = True
    order: Optional[int] = None