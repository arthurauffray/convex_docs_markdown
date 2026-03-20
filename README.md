# 🚀 Convex Docs Markdown

> **Mirroring the Convex Documentation in clean, structured Markdown.**

An offline-first, LLM-optimized collection of the entire Convex documentation. Every guide, concept, and SDK reference — organized and ready for your next project.

---
#### Note: read [structure.md](/structure.md) to understand definitions and available categories.
----

## ✨ Features

- 🏎️ **Optimized for LLMs**: Perfectly formatted for RAG (Retrieval Augmented Generation) and AI context.
- 📂 **Structured Layout**: Mirrors the official [Convex Documentation](https://docs.convex.dev).
- 🔍 **Searchable**: Grep your way through the entire Convex ecosystem in milliseconds.
- 📄 **Clean Markdown**: Zero fluff, just the docs.

## 📁 Repository Structure

The documentation is organized by main categories and subcategories:

```text
docs/
├── agents/                 # Background agents and workflows
├── auth/                   # Authentication (AuthKit, Custom Auth, etc.)
├── client/                 # SDKs for React, Next.js, Python, Rust, etc.
├── database/               # Schemas, Queries, Indexes, Types...
├── functions/              # Queries, Mutations, Actions...
├── production/             # Hosting, Environment Variables...
└── ... and 10+ more categories
```

## 🚀 Getting Started

Simply clone the repo and start reading. If you're using this with an AI assistant (like Claude or ChatGPT), point it towards specific files for instant context:

```bash
# Example: Using grep to find transaction examples
grep -rn "mutation" docs/functions/
```

## 🛠️ Built for Developers

Whether you're building a new real-time app or debugging a complex auth flow, having the docs at your fingertips (without the browser overhead) is a game changer.

- **Fast**: No loading states, just text.
- **Offline**: Works in the air, on a train, or in a bunker.
- **Accurate**: Extracted directly from the open-source Convex backend repository.

---

*Note: This repository is a community-maintained mirror and is not affiliated with Convex.*
