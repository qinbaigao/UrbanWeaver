# UrbanWeaver

**English** | [简体中文](README.zh-CN.md)

**From Streets to Rooms: Building Fine-Grained Urban Simulation Environments**

UrbanWeaver turns a text brief into a city with connected streets, buildings, floors, rooms and furniture. Its agents exchange spatial constraints across scales, check candidate layouts against the compiled geometry, and can revise a bounded part of a scene. You can export the result to OpenUSD, explore it in the bundled Web Viewer, or edit an existing city. The Python package and CLI are named `urbanweaver`.

![Figure 1. A city overview, two furnished rooms with mobile robots, an office floor plan and street-level interaction.](docs/media/figure1.png)

## Generate a first city offline

From the repository root in a Python 3.10 or 3.11 environment, run:

```bash
python -m pip install -e .
python -m urbanweaver generate --spec examples/residential_neighborhood.json \
  --output outputs/first_city --backend openusd
python -m urbanweaver validate outputs/first_city/city.json
python -m urbanweaver view outputs/first_city
```

This CPU example generates a 20-building neighborhood and opens the prebuilt Viewer. For a mixed district or a high-rise district, choose another scene specification in [examples](examples).

## Generate from a text instruction

Start an OpenAI-compatible multimodal model server, set the model name and endpoints in a local copy of the configuration, and install Chromium for visual review:

```bash
cp configs/full_pipeline.env configs/pipeline.local.env
python -m pip install playwright pillow 'shapely>=2.1,<3'
python -m playwright install chromium
URBANWEAVER_CONFIG=configs/pipeline.local.env bash scripts/run_urbanweaver_pipeline.sh \
  "Build a mixed district with ten buildings, connected streets, and a small park. Furnish ten rooms across three buildings." \
  outputs/mixed_district
```

Set `LLM_BASE_URL`, `VLM_BASE_URL`, `LLM_MODEL` and `VLM_MODEL` for your service. The defaults use a local endpoint on port 8000 serving `cityg-llm`. Choose an empty output directory. The runner prints the generation, review and portable Viewer paths as it finishes.

## Assets and optional services

The [UrbanWeaver asset pack](https://huggingface.co/datasets/qinbaigaogao/UrbanWeaver-Assets) includes city assets, textures and HSSD furniture. Accept the asset licenses once on the dataset page. On Linux or macOS, run the following from the repository root. If you are already logged in, skip the first command.

```bash
hf auth login
hf download qinbaigaogao/UrbanWeaver-Assets --repo-type dataset --local-dir ../UrbanWeaver-Assets
python ../UrbanWeaver-Assets/install_assets.py --project .
```

The installer registers the downloaded assets for the generation pipeline. If a requested room layout needs furniture that is unavailable, the pipeline reports partial furnishing coverage.

If you only need ground textures for grass and paving, run `python scripts/download_polyhaven_ground_materials.py`.

To enable missing-asset generation, configure an existing Hunyuan worker with `ASSET_GENERATION_ENABLED=true` and `ASSET_URL`. To start a worker locally, prepare its model environment and CUDA extensions, set `ASSET_WORKER_AUTO_START=true`, and export `URBANWEAVER_ASSET_PYTHON`, `URBANWEAVER_HUNYUAN_REPO`, `URBANWEAVER_HUNYUAN_MODEL_ROOT` and `URBANWEAVER_HUNYUAN_T2I_MODEL`. The worker GPU is selected by `ASSET_WORKER_GPU` in the pipeline configuration.

## Working with the result

- For supported edit instructions and protected scene state, see [scene editing](docs/editing.md).
- For reproducible screenshots and visual review, see [headless rendering](docs/headless_rendering.md).
- For CPU physics validation, use the separate environment in [ovphysx.yml](environments/ovphysx.yml).
- The project code is licensed under [Apache 2.0](LICENSE). See the [third-party notices](THIRD_PARTY_NOTICES.md) for upstream terms.

## Robot delivery across two buildings

A Fetch robot collects a cup in room A403, descends by elevator, crosses the street and takes a second elevator to room B716, where it places the cup on a table. The 72-second scripted demonstration follows the route through corridors, entrances and a marked crossing.

https://github.com/user-attachments/assets/828aa053-e425-4e9c-9de8-03fb6ca75c56
