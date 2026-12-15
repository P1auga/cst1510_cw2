# Week 12 - Reflection Questions

1. **Why must the assistant reply be added to the messages list after each turn?**
   The API is stateless, so it has no memory of the previous call. If the reply is not
   appended, the next request contains only the user's latest message and the model cannot
   refer to what it just said - the conversation falls apart.

2. **`stream=True` vs `stream=False`?**
   With `stream=False` the call blocks until the whole answer is generated and returns it in
   one piece. With `stream=True` the tokens arrive incrementally as they are produced, so the
   user sees the reply appear word by word instead of staring at a blank screen.

3. **Why never send real user passwords or sensitive data to the OpenAI API?**
   The data leaves your machine and is processed on a third party's infrastructure, where it
   may be logged or retained. Sending it breaks GDPR/data-protection duties and turns any
   provider-side breach into a breach of your users' credentials.

4. **What is hallucination, and why validate outputs?**
   A hallucination is a confident but false statement - the model predicts plausible text
   rather than checking facts. Any output that drives a decision, a query or an action has to
   be verified against a real source, because the model gives no reliable signal that it is
   making something up.
