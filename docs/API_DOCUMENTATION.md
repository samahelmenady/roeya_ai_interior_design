# ROEYA API Documentation

Base URL (local): `http://127.0.0.1:5000`

---

## Health & Static Frontend

### `GET /`
Serves `frontend/index.html` when available, otherwise returns:
```json
{ "status": "ok", "message": "ROEYA API is running" }
```

### `GET /api/health`
Health check endpoint.
- **Response `200`:** `{ "status": "ok" }`

---

## Interior Design

### `POST /api/generate-design`
Generates a structured interior design concept and rendered visualization.

- **Headers:** `Content-Type: application/json`
- **Required fields:** `project_type` (`projectType`), `project_name` (`projectName`), and either `space_type` (`spaceType`) or `business_type` (`businessType`).
- **Optional fields:** `interior_style`, `mood`, `preferred_colors`, `colors_to_avoid`, `materials`, `furniture_requirements`, `lighting`, `personal_inspiration`, `uploads` (`spacePhoto`, `styleReference`, `brandLogo` as base64 data URIs).
- **Responses:**
  - `200 OK`: Full concept JSON including `design_brief`, `concept_summary`, `color_palette`, `materials`, `furniture_suggestions`, `lighting_suggestions`, `layout_suggestions`, `image_generation_prompt`, `negative_prompt`, `image_generation_status`, `image_provider`, `image_base64`, `image_mime_type`, `success`.
  - `400 Bad Request`: Missing JSON body or missing required fields.
  - `502 Bad Gateway`: Unexpected server failure.

---

## Furniture Price Estimator & Recommendations

### `GET /furniture/categories`
Returns the 12 supported furniture & decor categories with product counts and Arabic labels (`name_ar`).

### `GET /furniture/filters`
Returns cascading dynamic filter options for a category.
- **Query Params:**
  - `category` *(required)*: Category ID (e.g., `sofas_armchairs`).
  - `subcategory` *(optional)*
  - `furniture_type` *(optional)*
- **Responses:** `200 OK` | `400 Bad Request`

### `POST /furniture/predict`
Predicts furniture price in EGP using the CatBoost UI pipeline (`models/furniture_price_prediction_ui/best_model.joblib`).
- **Body (JSON):** `category` *(required)*, plus optional `subcategory`, `furniture_type`, `width`, `depth`, `height`, `n_seats`, `n_pieces`, `n_doors`, `n_drawers`, `n_shelves`, `has_storage`, `material`, `color`, `bed_size`, `upholstery_material`, `finish_type`, `mattress_firmness`, `configuration`, `product_range`.
- **Response `200 OK`:** `{ "predicted_price_egp": <float>, "currency": "EGP", ... }`

### `POST /furniture/recommend`
Returns top matching catalog products with local image URLs and Arabic translations.
- **Body (JSON):** Category and specification filters + optional `predicted_price_egp` and `limit` (default `4`).
- **Response `200 OK`:** `{ "recommendations": [...] }`

### `GET /furniture/images/<path:filename>`
Safely serves local IKEA product images from `data/images/images-us/` (blocks path traversal and non-image extensions).
