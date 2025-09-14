import sys

sys.path.append('../')

from fastapi import FastAPI, Form
from statistic.util.login_verifycode import util_login_validateCode

app = FastAPI()


@app.post("/api/v1/jwch/user/validateCode")
async def validate_code_v1(image: str = Form(...)):
    res = util_login_validateCode(image)
    return {"code": "200", "message": "success", "data": str(res)}


@app.post("/api/login/validateCode")
async def validate_code(validateCode: str = Form(...)):
    res = util_login_validateCode(validateCode)
    return {"message": str(res)}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=80)
