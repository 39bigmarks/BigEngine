using BigEngine.Engine;
using Raylib_cs;
using System.Numerics;

namespace BigEngine.Types
{
    internal class Prop3D : IObject
    {
        public string name { get; set; } = "Prop";
        public bool enabled { get; set; } = true;

        public string modelPath { get; set; }
        public Model model { get; set; }
        public Transform transform { get; set; } = new();

        public Prop3D(string modelPath)
        {
            this.modelPath = modelPath;
        }
        public Prop3D(Prop3D dupe)
        {
            modelPath = dupe.modelPath;
            transform = dupe.transform;
        }

        public void Load()
        {
            model = Raylib.LoadModel(modelPath);
        }

        public void Update()
        {
            unsafe
            {
                Vector3 axis;
                float angle;
                Raymath.QuaternionToAxisAngle(Raymath.QuaternionFromEuler(transform.rotation.X, transform.rotation.Y, transform.rotation.Z), &axis, &angle);
                Raylib.DrawModelEx(model, transform.position, axis, angle, transform.scale, Color.White);
            }
        }

        public void Unload() => Raylib.UnloadModel(model);
    }
}