package main

import (
	"embed"
	"io/fs"
	"os"
	"os/exec"
	"path/filepath"
	"syscall"
)

//go:embed web
var site embed.FS

func main() {
	base, err := os.UserCacheDir() // %LOCALAPPDATA% no Windows
	if err != nil {
		base = os.TempDir()
	}
	dir := filepath.Join(base, "SimuladosUFOP")
	fs.WalkDir(site, "web", func(p string, d fs.DirEntry, err error) error {
		if err != nil {
			return nil
		}
		rel, _ := filepath.Rel("web", filepath.FromSlash(p))
		dst := filepath.Join(dir, rel)
		if d.IsDir() {
			os.MkdirAll(dst, 0o755)
			return nil
		}
		info, _ := d.Info()
		if st, e := os.Stat(dst); e == nil && st.Size() == info.Size() && filepath.Ext(dst) == ".pdf" {
			return nil // PDF já extraído
		}
		data, _ := site.ReadFile(p)
		os.WriteFile(dst, data, 0o644)
		return nil
	})
	cmd := exec.Command("rundll32", "url.dll,FileProtocolHandler", filepath.Join(dir, "index.html"))
	cmd.SysProcAttr = &syscall.SysProcAttr{HideWindow: true}
	cmd.Start()
}
