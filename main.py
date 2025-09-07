from fastapi import FastAPI
from fastapi.responses import FileResponse
from . import utils, ai, models
import os, json, time

app = FastAPI(title="Instagram Analyzer")

metrics = {"requests": 0, "endpoints": {}}


# ------------------------
# Middleware
# ------------------------
@app.middleware("http")
async def track_requests(request, call_next):
    start = time.time()
    response = await call_next(request)
    elapsed = time.time() - start
    metrics["requests"] += 1
    ep = request.url.path
    if ep not in metrics["endpoints"]:
        metrics["endpoints"][ep] = {"count": 0, "time": 0}
    metrics["endpoints"][ep]["count"] += 1
    metrics["endpoints"][ep]["time"] += elapsed
    return response


# ------------------------
# Health Check
# ------------------------
@app.get("/health")
def health():
    return {"status": "ok"}


# ------------------------
# Collect Data
# ------------------------
@app.post("/collect-data")
def collect_data(payload: models.CollectRequest):
    path = os.path.join("backend", "data", "channel_data.json")
    if payload.use_mock:
        with open(os.path.join("backend", "data", "example_channel.json")) as f:
            data = json.load(f)
        utils.safe_write_json(path, data)
        return {"status": "mock data stored"}
    return {"status": "real API not implemented"}


# ------------------------
# Metrics
# ------------------------
@app.get("/metrics")
def get_metrics():
    return metrics


# ------------------------
# Summarize
# ------------------------
@app.get("/summarize")
def summarize():
    try:
        data = utils.safe_read_json("backend/data/channel_data.json")
        if not data:
            return {"error": "No data available. Please run /collect-data first."}

        # Simple fake summary for demo
        num_posts = len(data.get("posts", []))
        followers = data.get("profile", {}).get("followers", "N/A")

        summary_text = (
            f"This channel has {followers} followers and {num_posts} posts. "
            "Engagement is moderate, with consistent posting activity."
        )

        return {"summary": summary_text}

    except Exception as e:
        return {"error": str(e)}


# ------------------------
# Recommend Post
# ------------------------
@app.get("/recommend")
def recommend():
    data = utils.safe_read_json(os.path.join("backend", "data", "channel_data.json"))
    return ai.recommend_post(data)


# ------------------------
# Generate Thumbnail
# ------------------------
@app.post("/generate-thumbnail")
def generate_thumbnail(req: models.ThumbnailRequest):
    return ai.generate_thumbnail(req.caption)


# ------------------------
# Thumbnail Preview (NEW)
# ------------------------
@app.get("/thumbnail-preview")
def thumbnail_preview():
    """Serve the last generated thumbnail as a file."""
    path = "backend/outputs/next_post.png"
    if not os.path.exists(path):
        return {"error": "No thumbnail generated yet"}
    return FileResponse(path, media_type="image/png")
