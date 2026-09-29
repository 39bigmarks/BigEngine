using Raylib_cs;

namespace BigEngine.Editor.GUI
{
    public interface IElement
    {
        public void Draw();
    }

    public static class GUIManager
    {
        public static float guiScale = 2f;
        public static Color surfaceColor = new(192, 192, 192);
        public static Color highlight1Color = new(223, 223, 223);
        public static Color highlight2Color = new(255, 255, 255);
        public static Color shadow1Color = new(128, 128, 128);
        public static Color shadow2Color = new(0, 0, 0);

        private static List<IElement> elements = [
            new DialogBox("Dialog 1", new(200, 200, new(240, 70)))
        ];

        public static void Draw()
        {
            for (int i = 0; i < elements.Count; i++)
                elements[i].Draw();
        }
    }
}
