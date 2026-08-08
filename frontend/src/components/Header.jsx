function Header() {
  return (
    <header className="h-20 border-b border-slate-700/60 flex items-center justify-between px-8 bg-[#0B1220]/95 backdrop-blur">

      <div>
        <h1 className="text-2xl font-bold tracking-tight">
          🧠 Nova AI
        </h1>
        <p className="text-sm text-slate-400">
          Enterprise Knowledge Assistant
        </p>
      </div>

      <div className="flex items-center gap-4">

        <div className="hidden sm:flex items-center gap-2 px-3 py-1.5 rounded-full bg-slate-800/80 border border-slate-700 text-xs text-slate-300">
          🤖 Gemini 2.5 Flash
        </div>

        <div className="flex items-center gap-2 text-sm text-green-400">
          <span className="w-2.5 h-2.5 rounded-full bg-green-500 shadow-lg shadow-green-500/30" />
          Online
        </div>

      </div>

    </header>
  );
}

export default Header;