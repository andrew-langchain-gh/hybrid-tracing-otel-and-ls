import openai
from dotenv import load_dotenv

from langsmith import Client, traceable, tracing_context
from langsmith.run_trees import WriteReplica
from langsmith.wrappers import wrap_openai

openai_client: openai.Client


@traceable()
def joke():
    response = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Tell me a short joke."}],
    )
    return response.choices[0].message.content


def main():
    load_dotenv()

    global openai_client
    openai_client = wrap_openai(openai.Client())

    ls_client = Client()
    otel_client = Client(tracing_mode="otel")
    hybrid_client = Client(tracing_mode="hybrid")

    replica_ls = WriteReplica(client=ls_client)
    replica_otel = WriteReplica(client=otel_client)
    replica_hybrid = WriteReplica(client=hybrid_client)

    with tracing_context(replicas=[replica_ls]):
        print(joke())

    with tracing_context(replicas=[replica_otel]):
        print(joke())

    with tracing_context(replicas=[replica_hybrid]):
        print(joke())


if __name__ == "__main__":
    main()
