# Week 11 - Reflection Questions

1. **Why do we need `st.session_state` instead of regular variables?**
   Streamlit re-runs the whole script top to bottom on every interaction, so ordinary
   variables are recreated and lose their values. `st.session_state` persists across
   reruns for the life of the session, which is why login flags and usernames survive.

2. **What does `st.stop()` do in the authentication guard?**
   It halts the script immediately at that point, so no code below it runs. In the guard
   that means the protected content is never rendered for a logged-out user.

3. **Why use `st.form()` instead of regular `st.text_input()` + `st.button()`?**
   A form batches its widgets: the script only reruns when the submit button is pressed,
   not on every keystroke. For a login that avoids a rerun per character typed.
