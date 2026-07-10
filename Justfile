set dotenv-load := true

build:
    docker build -t graph-agent:latest --target production .

run: build
    docker run --rm -p 8000:8000 \
        -v ~/.config/gcloud/application_default_credentials.json:/app/.config/gcloud/application_default_credentials.json:ro \
        -e GOOGLE_APPLICATION_CREDENTIALS=/app/.config/gcloud/application_default_credentials.json \
        -e GOOGLE_CLOUD_PROJECT="{{env_var('GOOGLE_CLOUD_PROJECT')}}" \
        -e GOOGLE_CLOUD_LOCATION="{{env_var('GOOGLE_CLOUD_LOCATION')}}" \
        -e MODEL_NAME="{{env_var('MODEL_NAME')}}" \
        graph-agent:latest

lint:
    docker build -t graph-agent:lint --target lint .
