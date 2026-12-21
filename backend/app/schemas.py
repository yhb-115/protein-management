"""请求体格式（Pydantic 模型）：前端发来的 JSON 必须先过这一关，格式不对 FastAPI 自动报 422。"""

from datetime import date

from pydantic import BaseModel, Field, field_validator


class RegisterIn(BaseModel):
    """注册请求体：POST /api/auth/register"""

    username: str = Field(min_length=2, max_length=20, description="用户名，2~20 个字符")
    password: str = Field(min_length=4, max_length=64, description="密码，至少 4 位")

    @field_validator("username")
    @classmethod
    def username_not_blank(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("用户名不能全是空格")
        return v


class LoginIn(BaseModel):
    """登录请求体：POST /api/auth/login"""

    username: str
    password: str


class GoalIn(BaseModel):
    """修改每日目标请求体：PUT /api/users/me/goal"""

    daily_goal: float = Field(gt=0, le=500, description="每日蛋白质目标（克），必须大于 0")


class IntakeIn(BaseModel):
    """添加饮食记录请求体：POST /api/intake"""

    food_id: int = Field(gt=0, description="食物 id（foods 表里的 id）")
    weight: float = Field(gt=0, le=5000, description="吃了几克，必须大于 0")
    record_date: date | None = Field(default=None, description="日期 YYYY-MM-DD，不填就是今天")