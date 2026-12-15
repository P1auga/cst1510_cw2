# Task 12 - Deploy to Streamlit Community Cloud

1. Sign in at https://share.streamlit.io with the GitHub account holding the repository.
2. **New app** → pick the repository and branch (`main`).
3. Set **Main file path** to `main.py`.
   Streamlit discovers pages in `pages/` automatically (Data, Dashboard, Manage, Ask AI).
   Run from the project root so the scripts' `DATA/...` paths resolve.
4. Open **Advanced settings → Secrets** and add the key there rather than in the repo:
   ```
   AI_API_KEY = "your-key-here"
   ```
   This is what `st.secrets["AI_API_KEY"]` reads on the deployed app; the value is stored
   in Streamlit's app settings, not in the repository. A local copy at
   `.streamlit/secrets.toml` is only used when running locally.
5. Set the Python version if prompted, then **Deploy** and wait for the build log to finish.
6. Test the public URL:
   - the login page loads and rejects wrong credentials;
   - a registered account logs in and reaches the Dashboard;
   - opening the Dashboard while logged out shows the guard warning;
   - the Ask AI page returns a reply (and shows a clear message if the secret
     was not added).
7. Submit the public URL.
