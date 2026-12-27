from langchain_core.output_parsers import JsonOutputParser

from app.model import model
from app.prompts import test_case_prompt
from app.schemas import TestCaseCollection

# Initialize JSON parser
parser = JsonOutputParser()

# LCEL pipeline
chain = test_case_prompt | model | parser


def generate_test_case(requirement: str):

    result = chain.invoke({
        "requirement": requirement
    })

    print("\nDEBUG - Parser Output:")
    print(result)

    # Validate using Pydantic
    validated_result = TestCaseCollection.model_validate(result)

    return validated_result