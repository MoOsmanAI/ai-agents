from dotenv import load_dotenv

from agent import create_agent_deps, shipping_agent

print("[1] Starting script...", flush=True)

load_dotenv()
print("[2] Environment loaded", flush=True)

deps = create_agent_deps()
print("[3] Dependencies created", flush=True)

print("[4] Running shipping agent...", flush=True)

try:
    result = shipping_agent.run_sync(
        "ما الشحنات المتأخرة التي تحتاج متابعة؟",
        deps=deps,
    )

    print("[5] Agent finished successfully", flush=True)
    print(result.output.model_dump_json(indent=2))

except Exception as e:
    print(f"[ERROR] {type(e).__name__}: {e}", flush=True)
    raise