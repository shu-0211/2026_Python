from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Controller import router
import uvicorn

app = FastAPI()

# 프론트엔드 접근 허용
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Controller 라우터 등록
app.include_router(router)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8001)
    # 키밋오류
