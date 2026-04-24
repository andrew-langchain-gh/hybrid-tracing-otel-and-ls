# test-otel-only-tracing

## Configure the OTLP endpoint

By default, LangSmith's OTEL exporter sends traces to `https://api.smith.langchain.com/otel`. To redirect them to a local collector, set the following in `.env`:

```
OTEL_EXPORTER_OTLP_ENDPOINT="http://localhost:4318/v1/traces"
```

## Run the OTEL collector

```sh
docker run --rm -p 4317:4317 -p 4318:4318 \
  -v $(pwd)/otel-collector-config.yaml:/etc/otelcol-contrib/config.yaml \
  otel/opentelemetry-collector-contrib:latest
```

Traces are printed to stdout via the `debug` exporter.
