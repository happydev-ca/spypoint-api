from typing import Any


class SharedCamerasApiResponse:

    @classmethod
    def from_json(cls, data: list[dict[str, Any]]) -> list[str]:
        if not data:
            return []
        return [SharedCamerasApiResponse.camera_id_from_json(d) for d in data[0].get('sharedCameras',[])]

    @classmethod
    def camera_id_from_json(cls, data: dict[str, Any]) -> str:
        return data['cameraId']
