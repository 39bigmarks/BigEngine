using Raylib_cs;

namespace BigEngine.Editor.GUI
{
    internal class DialogBox : IElement
    {
        public string title;
        public Rectangle rec;
        public List<IElement> contents = [];

        public DialogBox(string title, Rectangle rec)
        {
            this.title = title;
            this.rec = rec;
        }

        public void Draw()
        {
            Raylib.DrawRectangleRec(rec, GUIManager.surfaceColor);
            Raylib.DrawLineEx(rec.Position, new(rec.X + rec.Width, rec.Y), 2*GUIManager.guiScale, GUIManager.highlight2Color);
            Raylib.DrawLineEx(rec.Position, new(rec.X, rec.Y + rec.Height), 2*GUIManager.guiScale, GUIManager.highlight2Color);
            Raylib.DrawLineEx(new(rec.X + rec.Width, rec.Y + rec.Height), new(rec.X + rec.Width, rec.Y), 2*GUIManager.guiScale, GUIManager.shadow2Color);
            Raylib.DrawLineEx(new(rec.X + rec.Width, rec.Y + rec.Height), new(rec.X, rec.Y + rec.Height), 2*GUIManager.guiScale, GUIManager.shadow2Color);
            rec.Shrink(1);
            Raylib.DrawLineEx(rec.Position, new(rec.X + rec.Width, rec.Y), 1*GUIManager.guiScale, GUIManager.highlight1Color);
            Raylib.DrawLineEx(rec.Position, new(rec.X, rec.Y + rec.Height), 1*GUIManager.guiScale, GUIManager.highlight1Color);
            Raylib.DrawLineEx(new(rec.X + rec.Width, rec.Y + rec.Height), new(rec.X + rec.Width, rec.Y), 1*GUIManager.guiScale, GUIManager.shadow1Color);
            Raylib.DrawLineEx(new(rec.X + rec.Width, rec.Y + rec.Height), new(rec.X, rec.Y + rec.Height), 1*GUIManager.guiScale, GUIManager.shadow1Color);
            rec.Grow(1);
        }
    }
}
