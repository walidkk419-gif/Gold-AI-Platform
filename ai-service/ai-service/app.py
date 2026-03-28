 from flask import Flask, jsonify
import ee

ee.Initialize()
app = Flask(__name__)

area = ee.Geometry.Rectangle([4.5, 22.0, 6.5, 23.5])

@app.route("/gee")
def gee_data():
    s2 = ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED').filterBounds(area).median()
    ndvi = s2.normalizedDifference(['B8','B4'])

    pts = ee.FeatureCollection.randomPoints(region=area, points=20)

    def score(f):
        val = ndvi.reduceRegion(ee.Reducer.mean(), f.geometry(), 30).get('nd')
        return f.set('score', val)

    scored = pts.map(score)
    features = scored.getInfo()['features']

    result = []
    for f in features:
        coords = f['geometry']['coordinates']
        score = f['properties'].get('score', 0)
        result.append({"lat": coords[1], "lon": coords[0], "score": score})

    return jsonify(result)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8000)
