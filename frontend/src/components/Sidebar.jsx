function Sidebar({ documents }) {
  return (
    <aside className="w-72 border-r border-slate-700/60 bg-[#0B1220] p-5 overflow-y-auto">

      <div className="flex items-center justify-between mb-5">

        <h2 className="text-lg font-semibold">
          📂 Documents
        </h2>

        <span className="text-xs px-2 py-1 rounded-full bg-slate-800 text-slate-400">
          {documents.length}
        </span>

      </div>

      {documents.length === 0 ? (
        <div className="text-sm text-slate-500 text-center mt-10">
          No documents uploaded.
        </div>
      ) : (

        <div className="space-y-2">

          {documents.map((doc) => (

            <div
              key={doc}
              title={doc}
              className="group flex items-center gap-3 p-3 rounded-xl bg-slate-800/70 border border-transparent hover:border-slate-600 hover:bg-slate-800 transition-all duration-200"
            >

              <div className="w-9 h-9 shrink-0 rounded-lg bg-blue-500/10 flex items-center justify-center">
                📄
              </div>

              <span className="text-sm text-slate-300 truncate group-hover:text-white">
                {doc}
              </span>

            </div>

          ))}

        </div>

      )}

    </aside>
  );
}

export default Sidebar;