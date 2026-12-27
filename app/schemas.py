from pydantic import BaseModel, Field
from typing import Literal


class TestCase(BaseModel):

    test_case_id: str = Field(description="Unique test case ID")

    scenario: str = Field(description="Test scenario")

    priority: Literal["High", "Medium", "Low"]

    steps: list[str] = Field(description="List of test execution steps")

    expected_result: str = Field(description="Expected result")


class TestCaseCollection(BaseModel):

    test_cases: list[TestCase]