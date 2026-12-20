import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.Function;

public class MakeMain extends GhidraScript {
    public void run() throws Exception {
        Address a = toAddr(0x1220);
        disassemble(a);
        if (getFunctionAt(a) == null) {
            createFunction(a, "main");
        }
    }
}
