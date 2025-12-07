from fastapi import APIRouter, status, Request
from Services.solicitud_service import FriendRequestsService
_service = FriendRequestsService()

router = APIRouter()


@router.get("")
async def listar_friend_requests():
    return _service.listar_friend_requests()


@router.post("")
async def crear_friend_request(request:Request):
    data = await request.json()
    return _service.crear_friend_request(data)


@router.put("/{id}")
async def responder_friend_request(id, request:Request):
    data = await request.json()
    return _service.responder_friend_request(int(id), data)
