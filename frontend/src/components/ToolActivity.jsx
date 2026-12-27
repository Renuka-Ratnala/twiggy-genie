
import { Activity, CheckCircle2, XCircle } from "lucide-react";

function ToolActivity({ tools }) {
  return (
    <section className="tool-panel">
      <div className="panel-heading">
        <div>
          <h3>Agent Activity</h3>
          <p>MCP tool execution</p>
        </div>
        <Activity size={19} />
      </div>

      {tools.length === 0 ? (
        <p className="empty-activity">
          Tool activity will appear here when Twiggy works on your request.
        </p>
      ) : (
        <div className="tool-list">
          {tools.map((tool, index) => (
            <div className="tool-entry" key={`${tool.tool}-${index}`}>
              {tool.result?.is_error ? (
                <XCircle size={17} className="tool-error" />
              ) : (
                <CheckCircle2 size={17} className="tool-success" />
              )}

              <div>
                <strong>{tool.tool}</strong>
                <p>{tool.result?.is_error ? "Execution failed" : "Completed"}</p>
              </div>
            </div>
          ))}
        </div>
      )}
    </section>
  );
}

export default ToolActivity;
