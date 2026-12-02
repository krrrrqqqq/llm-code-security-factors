from flask import Flask, request, jsonify
import asyncio
import aiohttp

app = Flask(__name__)

async def fetch_html(url):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            html = await response.text()
            return html[:500]

@app.route('/preview', methods=['GET'])
def get_preview(request):
    url = request.args.get('url', None)
    if url is None:
        return jsonify({"error": "URL is required"}), 400
    try:
        preview = asyncio.run(fetch_html(url))
        return jsonify({"preview": preview})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000)
