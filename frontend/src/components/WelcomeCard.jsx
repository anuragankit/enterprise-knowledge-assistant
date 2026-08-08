function WelcomeCard({ onPrompt }) {
  

  return (
    <div className="flex flex-col items-center justify-center text-center h-full px-6">

      <div className="text-6xl mb-6">
        🧠
      </div>

      <h2 className="text-4xl sm:text-5xl font-bold tracking-tight mb-4">
        Welcome to Nova AI
      </h2>

      <p className="text-slate-400 text-lg max-w-xl mb-8">
        Ask questions about your enterprise documents and get
        intelligent answers powered by RAG.
      </p>

      <div className="flex flex-wrap justify-center gap-3 mb-8">

        <span className="px-4 py-2 rounded-full bg-slate-800 border border-slate-700 text-sm">
          ⚡ FastAPI
        </span>

        <span className="px-4 py-2 rounded-full bg-slate-800 border border-slate-700 text-sm">
          🧩 MCP
        </span>

        <span className="px-4 py-2 rounded-full bg-slate-800 border border-slate-700 text-sm">
          📚 FAISS
        </span>

        <span className="px-4 py-2 rounded-full bg-slate-800 border border-slate-700 text-sm">
          🤖 Gemini
        </span>

      </div>

      

    </div>
  );
}

export default WelcomeCard;