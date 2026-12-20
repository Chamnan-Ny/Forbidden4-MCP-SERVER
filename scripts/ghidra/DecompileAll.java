// Decompile every function in the current program and write C-like output.
// Usage from analyzeHeadless:
//   -postScript DecompileAll.java /path/to/output.c
import java.io.FileWriter;
import java.io.PrintWriter;

import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.Function;

public class DecompileAll extends GhidraScript {
    @Override
    public void run() throws Exception {
        DecompInterface ifc = new DecompInterface();
        ifc.toggleCCode(true);
        ifc.toggleSyntaxTree(true);
        if (!ifc.openProgram(currentProgram)) {
            println("DecompileAll: could not open program");
            return;
        }
        String output = "/tmp/decompiled.c";
        String[] args = getScriptArgs();
        if (args.length > 0) {
            output = args[0];
        }
        StringBuilder sb = new StringBuilder();
        int count = 0;
        for (Function function : currentProgram.getFunctionManager().getFunctions(true)) {
            if (monitor.isCancelled()) {
                break;
            }
            DecompileResults results = ifc.decompileFunction(function, 60, monitor);
            if (results != null && results.decompileCompleted()) {
                sb.append("// ").append(function.getName())
                  .append(" @ ").append(function.getEntryPoint()).append("\n");
                sb.append(results.getDecompiledFunction().getC()).append("\n\n");
                count++;
            }
        }
        try (PrintWriter writer = new PrintWriter(new FileWriter(output))) {
            writer.print(sb.toString());
        }
        println("DecompileAll: wrote " + count + " functions to " + output);
    }
}
