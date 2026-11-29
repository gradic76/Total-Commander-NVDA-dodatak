// Helper for "!" lines in the phase 0 steps files: TC commands (WM_USER+51), the internal
// interface WM_USER+50 and a list of TC's child windows, to compare handles.
using System; using System.Text; using System.Collections.Generic; using System.Runtime.InteropServices;
public static class Tc {
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern IntPtr FindWindow(string c, string t);
  [DllImport("user32.dll")] static extern IntPtr PostMessage(IntPtr h, int m, IntPtr w, IntPtr l);
  [DllImport("user32.dll")] static extern IntPtr SendMessageTimeout(IntPtr h, int m, IntPtr w, IntPtr l, int flags, int ms, out IntPtr r);
  delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] static extern bool EnumChildWindows(IntPtr p, EnumProc f, IntPtr l);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetClassName(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] static extern IntPtr GetParent(IntPtr h);
  [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
  static IntPtr Top() { return FindWindow("TTOTAL_CMD", null); }
  // A TC command by number from TOTALCMD.INC, e.g. 490 = cm_Config.
  public static void Cmd(int n) { PostMessage(Top(), 0x400 + 51, (IntPtr)n, IntPtr.Zero); }
  public static string U50(int w) {
    IntPtr r; IntPtr ok = SendMessageTimeout(Top(), 0x400 + 50, (IntPtr)w, IntPtr.Zero, 2, 2000, out r);
    return ok == IntPtr.Zero ? "timeout" : ((long)r).ToString("X");
  }
  public static List<string> U50All() {
    var o = new List<string>();
    int[] ws = { 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 1000, 1001, 1002, 1003, 1004, 1005, 1006, 1007 };
    foreach (int w in ws) o.Add(w + " -> " + U50(w));
    return o;
  }
  // Both panels to these folders (TC's WM_COPYDATA "CD": left, CR, right; ASCII paths).
  [StructLayout(LayoutKind.Sequential)] struct COPYDATA { public IntPtr dwData; public int cbData; public IntPtr lpData; }
  [DllImport("user32.dll")] static extern IntPtr SendMessage(IntPtr h, int m, IntPtr w, ref COPYDATA l);
  public static void CD(string left, string right) {
    byte[] b = Encoding.Default.GetBytes(left + "\r" + right + "\0\0");
    IntPtr p = Marshal.AllocHGlobal(b.Length); Marshal.Copy(b, 0, p, b.Length);
    var d = new COPYDATA { dwData = (IntPtr)('C' + 256 * 'D'), cbData = b.Length, lpData = p };
    SendMessage(Top(), 0x4A, IntPtr.Zero, ref d); Marshal.FreeHGlobal(p);
  }
  [DllImport("user32.dll")] static extern IntPtr GetForegroundWindow();
  // Class and title of the foreground window and of its child windows.
  public static List<string> Fg() { return Tree(GetForegroundWindow()); }
  public static List<string> Children() { return Tree(Top()); }
  static List<string> Tree(IntPtr m) {
    var o = new List<string>();
    var mc = new StringBuilder(80); GetClassName(m, mc, 80); o.Add("window " + ((long)m).ToString("X") + " " + mc);
    EnumChildWindows(m, (h, l) => {
      var c = new StringBuilder(80); GetClassName(h, c, 80);
      var t = new StringBuilder(200); GetWindowText(h, t, 200);
      o.Add(((long)h).ToString("X") + " parent " + ((long)GetParent(h)).ToString("X") + " " + c + (IsWindowVisible(h) ? "" : " hidden") + " '" + t + "'");
      return o.Count < 150;
    }, IntPtr.Zero);
    return o;
  }
}
