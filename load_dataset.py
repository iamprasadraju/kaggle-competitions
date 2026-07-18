import io
import ssl
import urllib.request
import pandas as pd

def load_df(url: str) -> pd.DataFrame:
    context = ssl._create_unverified_context()
    with urllib.request.urlopen(url, context=context) as response:
        return pd.read_csv(io.BytesIO(response.read()))