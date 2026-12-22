# Brick Breaker

A pygame-ce brick breaker game that can run as a desktop app or in a web browser.

## Run in a browser locally

Install pygbag and start its local web server:

```sh
python -m pip install pygbag
pygbag --PYBUILD 3.12 .
```

Open the address printed by pygbag (usually `http://localhost:8000`). Move the
paddle with the left/right arrow keys or A/D.

## Deploy to Azure

The GitHub Actions workflow builds the game with pygbag and deploys the static
browser build to Azure Static Web Apps whenever code is pushed to `main`.

1. Create an Azure Static Web App. This project supplies its own workflow, so
   choose the **Other** deployment source if Azure asks for a source.
2. In the Azure portal, copy the app's deployment token.
3. In the GitHub repository, open **Settings → Secrets and variables →
   Actions** and add a repository secret named
   `AZURE_STATIC_WEB_APPS_API_TOKEN` containing that token.
4. Push a commit to `main`, or run **Deploy Brick Breaker to Azure** from the
   repository's **Actions** tab.

After the workflow succeeds, the Azure Static Web Apps overview shows the
public URL for the game.
