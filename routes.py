from fastapi import APIRouter, HTTPException, status
from typing import List, Dict, Any
from bson import ObjectId
from database import content_collection, MAIN_DOCUMENT_ID
from models import (
    SiteContent, UpdateHeaderRequest, FeatureOperation,
    ClubOperation, NewsOperation, EventOperation,
    Feature, Club, News, Event, MainBet, Contact
)

router = APIRouter()

# Helper para obtener el documento
async def get_main_document():
    try:
        # Convertir string ID a ObjectId
        doc = await content_collection.find_one({"_id": ObjectId(MAIN_DOCUMENT_ID)})
        if not doc:
            raise HTTPException(404, "Documento principal no encontrado")
        doc["_id"] = str(doc["_id"])
        return doc
    except Exception as e:
        raise HTTPException(500, f"Error al obtener documento: {str(e)}")
# Helper para actualizar campos específicos
async def update_field(field_path: str, value: Any):
    try:
        result = await content_collection.update_one(
            {"_id": ObjectId(MAIN_DOCUMENT_ID)},
            {"$set": {field_path: value}}
        )
        if result.modified_count == 0:
            raise HTTPException(400, "No se pudo actualizar el documento")
        return {"message": "Actualizado correctamente", "field": field_path}
    except Exception as e:
        raise HTTPException(500, f"Error al actualizar: {str(e)}")

# ============ HEADER ============
@router.get("/header")
async def get_header():
    doc = await get_main_document()
    return doc.get("header")

@router.put("/header")
async def update_header(update: UpdateHeaderRequest):
    doc = await get_main_document()
    header = doc.get("header", {})
    
    if update.welcomeMessage:
        header["welcomeMessage"] = update.welcomeMessage
    if update.primaryTitle:
        header["titles"]["primary"] = update.primaryTitle
    if update.secondaryTitle:
        header["titles"]["secondary"] = update.secondaryTitle
    
    return await update_field("header", header)

# ============ FEATURES ============
@router.get("/features")
async def get_features():
    doc = await get_main_document()
    return doc.get("features", [])

@router.post("/features")
async def add_feature(feature: Feature):
    doc = await get_main_document()
    features = doc.get("features", [])
    
    # Verificar si ya existe label
    if any(f["label"] == feature.label for f in features):
        raise HTTPException(400, f"Ya existe una feature con label '{feature.label}'")
    
    features.append(feature.dict())
    return await update_field("features", features)

@router.put("/features/{label}")
async def update_feature(label: str, feature: Feature):
    doc = await get_main_document()
    features = doc.get("features", [])
    
    for i, f in enumerate(features):
        if f["label"] == label:
            features[i] = feature.dict()
            return await update_field("features", features)
    
    raise HTTPException(404, f"Feature con label '{label}' no encontrada")

@router.delete("/features/{label}")
async def delete_feature(label: str):
    doc = await get_main_document()
    features = doc.get("features", [])
    
    new_features = [f for f in features if f["label"] != label]
    if len(new_features) == len(features):
        raise HTTPException(404, f"Feature con label '{label}' no encontrada")
    
    return await update_field("features", new_features)

# ============ MAIN BET ============
@router.get("/mainbet")
async def get_mainbet():
    doc = await get_main_document()
    return doc.get("mainBet")

@router.put("/mainbet")
async def update_mainbet(mainbet: MainBet):
    return await update_field("mainBet", mainbet.dict())

@router.patch("/mainbet/{field}")
async def update_mainbet_field(field: str, value: Any):
    doc = await get_main_document()
    mainbet = doc.get("mainBet", {})
    
    if field not in mainbet:
        raise HTTPException(404, f"Campo '{field}' no existe en mainBet")
    
    mainbet[field] = value
    return await update_field("mainBet", mainbet)

# ============ COMMUNITY ============
@router.get("/community")
async def get_community():
    doc = await get_main_document()
    return doc.get("community")

@router.put("/community/title")
async def update_community_title(title: str):
    doc = await get_main_document()
    community = doc.get("community", {})
    community["title"] = title
    return await update_field("community", community)

@router.post("/community/advantages")
async def add_advantage(advantage: str):
    doc = await get_main_document()
    community = doc.get("community", {})
    advantages = community.get("advantages", [])
    advantages.append(advantage)
    community["advantages"] = advantages
    return await update_field("community", community)

@router.delete("/community/advantages/{advantage}")
async def delete_advantage(advantage: str):
    doc = await get_main_document()
    community = doc.get("community", {})
    advantages = community.get("advantages", [])
    
    if advantage not in advantages:
        raise HTTPException(404, f"Ventaja '{advantage}' no encontrada")
    
    advantages.remove(advantage)
    community["advantages"] = advantages
    return await update_field("community", community)

# ============ CLUBS ============
@router.get("/clubs")
async def get_clubs():
    doc = await get_main_document()
    return doc.get("clubs", [])

@router.post("/clubs")
async def add_club(club: Club):
    doc = await get_main_document()
    clubs = doc.get("clubs", [])
    
    if any(c["id"] == club.id for c in clubs):
        raise HTTPException(400, f"Ya existe un club con id {club.id}")
    
    clubs.append(club.dict())
    return await update_field("clubs", clubs)

@router.put("/clubs/{club_id}")
async def update_club(club_id: int, club: Club):
    doc = await get_main_document()
    clubs = doc.get("clubs", [])
    
    for i, c in enumerate(clubs):
        if c["id"] == club_id:
            clubs[i] = club.dict()
            return await update_field("clubs", clubs)
    
    raise HTTPException(404, f"Club con id {club_id} no encontrado")

@router.delete("/clubs/{club_id}")
async def delete_club(club_id: int):
    doc = await get_main_document()
    clubs = doc.get("clubs", [])
    
    new_clubs = [c for c in clubs if c["id"] != club_id]
    if len(new_clubs) == len(clubs):
        raise HTTPException(404, f"Club con id {club_id} no encontrado")
    
    return await update_field("clubs", new_clubs)

# ============ NEWS ============
@router.get("/news")
async def get_news():
    doc = await get_main_document()
    return doc.get("news", [])

@router.post("/news")
async def add_news(news: News):
    doc = await get_main_document()
    news_list = doc.get("news", [])
    
    # Generar nuevo ID
    max_id = max([n["id"] for n in news_list], default=0)
    news.id = max_id + 1
    
    news_list.append(news.dict())
    return await update_field("news", news_list)

@router.put("/news/{news_id}")
async def update_news(news_id: int, news: News):
    doc = await get_main_document()
    news_list = doc.get("news", [])
    
    for i, n in enumerate(news_list):
        if n["id"] == news_id:
            news.id = news_id
            news_list[i] = news.dict()
            return await update_field("news", news_list)
    
    raise HTTPException(404, f"Noticia con id {news_id} no encontrada")

@router.delete("/news/{news_id}")
async def delete_news(news_id: int):
    doc = await get_main_document()
    news_list = doc.get("news", [])
    
    new_news = [n for n in news_list if n["id"] != news_id]
    if len(new_news) == len(news_list):
        raise HTTPException(404, f"Noticia con id {news_id} no encontrada")
    
    return await update_field("news", new_news)

# ============ EVENTS ============
@router.get("/events")
async def get_events():
    doc = await get_main_document()
    return doc.get("events", [])

@router.post("/events")
async def add_event(event: Event):
    doc = await get_main_document()
    events = doc.get("events", [])
    
    if any(e["id"] == event.id for e in events):
        raise HTTPException(400, f"Ya existe un evento con id {event.id}")
    
    events.append(event.dict())
    return await update_field("events", events)

@router.put("/events/{event_id}")
async def update_event(event_id: str, event: Event):
    doc = await get_main_document()
    events = doc.get("events", [])
    
    for i, e in enumerate(events):
        if e["id"] == event_id:
            event.id = event_id
            events[i] = event.dict()
            return await update_field("events", events)
    
    raise HTTPException(404, f"Evento con id {event_id} no encontrado")

@router.delete("/events/{event_id}")
async def delete_event(event_id: str):
    doc = await get_main_document()
    events = doc.get("events", [])
    
    new_events = [e for e in events if e["id"] != event_id]
    if len(new_events) == len(events):
        raise HTTPException(404, f"Evento con id {event_id} no encontrado")
    
    return await update_field("events", new_events)

# ============ CONTACT ============
@router.get("/contact")
async def get_contact():
    doc = await get_main_document()
    return doc.get("contact")

@router.put("/contact")
async def update_contact(contact: Contact):
    return await update_field("contact", contact.dict())

# ============ DOCUMENTO COMPLETO ============
@router.get("/full")
async def get_full_document():
    doc = await get_main_document()
    # Remover _id para respuesta limpia
    doc.pop("_id", None)
    return doc

@router.get("/health")
async def health_check():
    try:
        # Verificar conexión a MongoDB
        await content_collection.database.client.admin.command('ping')
        
        # Verificar si el documento existe
        doc = await content_collection.find_one({"_id": ObjectId(MAIN_DOCUMENT_ID)})
        
        return {
            "status": "ok", 
            "database": "connected",
            "document": "exists" if doc else "not_found",
            "document_id": MAIN_DOCUMENT_ID
        }
    except Exception as e:
        return {
            "status": "error", 
            "database": "disconnected",
            "error": str(e)
        }