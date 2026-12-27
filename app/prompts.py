
from langchain_core.prompts import (
    ChatPromptTemplate,
    FewShotChatMessagePromptTemplate
)

# Step 1: Define examples
examples = [
    {
        "scenario": "Login with valid credentials",
        "result": "Expected: User successfully logs in. Priority: High."
    },
    {
        "scenario": "Login with invalid password",
        "result": "Expected: Error message is displayed. Priority: High."
    }
]

# Step 2: Define how each example should look
example_prompt = ChatPromptTemplate.from_messages([
    ("human", "{scenario}"),
    ("ai", "{result}")
])

# Step 3: Create few-shot prompt
few_shot_prompt = FewShotChatMessagePromptTemplate(
    example_prompt=example_prompt,
    examples=examples
)

# Step 4: Create final prompt
from langchain_core.prompts import ChatPromptTemplate



test_case_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an experienced Software Test Engineer.

        Generate relevant test cases from software requirements.
        Follow the style demonstrated in the examples.

        Each test case must contain:
        - test_case_id
        - scenario
        - priority
        - steps
        - expected_result

        Return ONLY valid JSON in this structure:

        {{
            "test_cases": [
                {{
                    "test_case_id": "TC001",
                    "scenario": "Login with valid credentials",
                    "priority": "High",
                    "steps": [
                        "Open login page",
                        "Enter username",
                        "Enter password",
                        "Click login"
                    ],
                    "expected_result": "User successfully logs in"
                }}
            ]
        }}

        Rules:
        - Do not include JSON schema definitions.
        - Do not include $defs.
        - Do not include explanations outside JSON.
        - Priority must be High, Medium, or Low.
        - Generate multiple relevant test cases.
        """
    ),
    few_shot_prompt,
    (
        "human",
        """
        Analyze this requirement and generate test cases:

        {requirement}
        """
    )
])
