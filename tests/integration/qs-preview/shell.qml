//@ pragma IconTheme saudad
//@ pragma ShellId saudad-preview
import QtQuick
import Quickshell
import Quickshell.Widgets

// Janela descartável: mostra os ícones do tema saudad pelo caminho do Quickshell (Quickshell.iconPath).
FloatingWindow {
    implicitWidth: 760
    implicitHeight: 420
    color: "#1B2230"
    Column {
        anchors.centerIn: parent
        spacing: 14
        Repeater {
            model: [16, 24, 32, 48]
            delegate: Row {
                id: row
                required property int modelData
                spacing: 18
                Repeater {
                    model: ["folder", "utilities-terminal", "web-browser", "battery-good", "network-wireless-signal-excellent",
                            "battery-good-symbolic", "network-wireless-signal-excellent-symbolic", "kitty", "firefox", "org.gnome.Nautilus"]
                    delegate: IconImage {
                        required property string modelData
                        implicitSize: row.modelData
                        source: Quickshell.iconPath(modelData, "image-missing")
                    }
                }
            }
        }
    }
}
