# Ongama Solange — Software Developer Portfolio

A six-page Streamlit portfolio with animated CSS, CV download, projects, skills, experience, education and contact options.

## Start locally

```powershell
cd ongama_portfolio
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Contact form

The contact form prepares an email using the visitor's email app by default. To enable direct delivery inside the website, configure SMTP credentials in `.streamlit/secrets.toml` (see `.streamlit_secrets_example.toml`). Use a dedicated app password or approved SMTP service, not your primary password. For public deployment, consider adding rate limiting and CAPTCHA to protect against spam. The SMTP configuration is optional.

## Links

GitHub uses `https://github.com/Solange2000`, the previously supplied profile, rather than the generic `github.com/account` link. Facebook uses a search link because no exact profile URL was supplied. Change `FACEBOOK` in `ui.py` once the profile URL is known.

## Notes

Featured projects are portfolio summaries, not claims that all source code is public or that the prototypes are production deployments. GitHub repository cards load live if GitHub's API is reachable; otherwise the rest of the page still works.


## Navigation and theme
The navigation is displayed horizontally at the top of every page; the Streamlit sidebar is hidden. Use the sun/moon icon at the right of the navigation to switch between dark and light modes. The selected theme persists across page navigation within the browser session. Requires a recent Streamlit version supporting `st.navigation(position="hidden")`.
