
from datetime import date

from pydantic_ai import Agent
from pydantic_ai.models.ollama import OllamaModel
from pydantic_ai.providers.ollama import OllamaProvider

from calendar_service import find_available_slots


model = OllamaModel(
    model_name="clinic-qwen-8192",
    provider=OllamaProvider(
        base_url="http://localhost:11434/v1"
    ),
)

test_agent = Agent(
    model=model,
    instructions=(
        "أنت مساعد حجز مواعيد عيادة أسنان. "
        "عندما يسأل المستخدم عن المواعيد المتاحة، "
        "يجب استدعاء get_available_appointments أولاً. "
        "لا تخترع مواعيد أو تواريخ."
    ),
)


@test_agent.tool_plain
def get_available_appointments(requested_date: date) -> str:
    """احصل على المواعيد المتاحة من Google Calendar لتاريخ محدد."""

    print(
        f"CALENDAR TOOL CALLED: {requested_date}",
        flush=True,
    )

    slots = find_available_slots(
        requested_date=requested_date,
        maximum_results=15,
    )

    if not slots:
        return "لا توجد مواعيد متاحة في هذا اليوم."

    return "\n".join(
        slot.start_time.strftime("%Y-%m-%d %H:%M")
        for slot in slots
    )


if __name__ == "__main__":
    result = test_agent.run_sync(
        "ما المواعيد المتاحة يوم 10 نوفمبر 2026؟"
    )

    print("\nAI RESPONSE:")
    print(result.output)
