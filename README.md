# Fault-Tolerant Distributed Storage System

A small containerized prototype for distributing file chunks across storage-node services. The API uses `reedsolo` to encode each chunk and stores file-to-node mappings in a separate metadata service. Docker Compose starts the API, metadata service, four storage nodes, and a recovery monitor.

> **Prototype status:** This repository demonstrates service layout and chunk storage. Metadata is held in memory and is lost when its container restarts. The recovery service currently reports node health and logs a recovery message; it does not reconstruct or restore chunks. There is not yet an API endpoint for retrieving and rebuilding an uploaded file.

## Architecture

| Service | Purpose | Host port |
| --- | --- | ---: |
| API server | Accepts uploads, divides the input into four chunks, encodes each chunk, and sends chunks to storage nodes | 9000 |
| Metadata service | Keeps the mapping from file IDs and chunk IDs to storage nodes in memory | 7000 |
| Storage nodes | Store chunk files on their container filesystem and expose a health endpoint | 8001–8004 |
| Recovery engine | Polls storage-node health endpoints and logs when a node is unavailable | No published port |

The API's internal Compose endpoints use service names such as `node1:8000` and `metadata:8000`. The Kubernetes manifests in `k8s/` are deployment examples and are separate from the Compose setup.

## Requirements

- Docker Desktop or Docker Engine with the Docker Compose plugin

## Run with Docker Compose

From the repository root:

```sh
docker compose up --build
```

Check the API:

```sh
curl http://localhost:9000/
```

Upload a file:

```sh
curl -F "file=@sample.txt" http://localhost:9000/upload
```

The response contains a generated `file_id` and the number of chunks stored. Each storage node's health endpoint is available at `http://localhost:8001/health` through `http://localhost:8004/health`.

Stop the services with `Ctrl+C`, or run `docker compose down` in another terminal.

## Source layout

```text
api-server/       Upload API and Reed-Solomon chunk encoding
metadata-service/ In-memory file and chunk metadata API
storage-node/     Chunk storage API
recovery-engine/  Storage-node health monitor
k8s/              Kubernetes deployment manifests
docker-compose.yml
```

## Current limitations

- The upload handler does not check storage or metadata service responses before reporting success.
- Encoded chunks are written to each container's writable layer; no persistent volumes are configured.
- Metadata is not persisted and there is no download or reconstruction flow.
- Recovery detects failed nodes but does not repair data.
- The Reed-Solomon codec adds parity bytes to each chunk independently; the current implementation does not create a coordinated erasure-coded stripe across nodes.

These limitations make the project suitable as a learning prototype, not as durable production storage.
