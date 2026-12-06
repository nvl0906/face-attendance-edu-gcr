from typing import Optional
from pydantic import BaseModel
from datetime import date, time
import uuid

class AddClassroomSchema(BaseModel):
    name: str
    start_morning: time
    end_morning: time
    start_afternoon: time
    end_afternoon: time

class DownloadExcelSchema(BaseModel):
    classroom_id: uuid.UUID
    classroom_name: str

class DayPoint(BaseModel):
    date: date
    morning_hours: float
    afternoon_hours: float
    total_hours: float
    expected_total_hours: float
    total_attendance_rate: Optional[float] = None
    late_minutes: int
    is_absent: bool


class StudentChart(BaseModel):
    student_id: str
    student_name: str
    start: date
    end: date
    points: list[DayPoint]

class SetHolidaySchema(BaseModel):
    isonholiday: bool