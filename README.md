<p align="center">
  <img height="256" align="center" src="resources/icons/logo.png">
</p>

# BigEngine
BigEngine is a cross-platform, 2D and 3D game/software engine written in C# and Raylib. A side project I'll hopefully finish one day.</p>
<span>

![GitHub License](https://img.shields.io/github/license/39bigmarks/BigEngine?style=for-the-badge)
![Static Badge](https://img.shields.io/badge/Status-Designing%20-blue?style=for-the-badge)

</span>

###### NOTE: While some AI has been used to help fix trivial issues, This project is _not_ vibe coded and will continue that way. A large amount of thought, care, and passion has been put into the design of every aspect of this engine.

## Design Goals
- **Easy:** Offer self-explanatory options and menus across the software, making it incredibly easy to pick up and use. (It's 2026, stop providing airplane controls for your apps.)
- **Simple:** Offer an overall simpler and more straightforward pipeline during development, internally and externally.
- **Feature-packed:** Include many built-in visual effects and other resources for developers to use out of the box while maintaining a small-ish file size.
- **Fast:** Offer very minimal wait times in general (from starting the editor up to building the game) for a better and faster experience.
- **Customizable:** Allow for extensive customization of the editor with things like themes and layouts, along with editor automation.
- **Documented:** Offer a well-documented internal API that can easily be expanded upon.

## Feature Roadmap
- [ ] Hub screen to list projects and change versions
- [ ] Efficient and self-explanatory workflow and engine architecture
- [x] Engine-specific Scripting language
- [ ] Visual Scripting (C# interchangable)
- [ ] Material Layering System
- [ ] Shader Nodes (GLSL interchangeable)
- [ ] Built-in [Gouraud](https://en.wikipedia.org/wiki/Gouraud_shading) & [Phong](https://en.wikipedia.org/wiki/Phong_shading) & [Blinn-Phong](https://en.wikipedia.org/wiki/Blinn%E2%80%93Phong_reflection_model) Support
- [ ] Built-in Realtime PBR Support
- [ ] Built-in [Radiance Cascades](https://radiance-cascades.com/)
- [ ] Built-in Post Processing effects
- [ ] Built-in Voxelized Physically-Based Audio
- [ ] HTRF
- [ ] Simple and self explanatory UI using [ImGUI](https://github.com/ocornut/imgui)
- [ ] Editor Customizability (e.g. swappable themes, layouts, etc.) using [GtkSharp](https://github.com/GtkSharp/GtkSharp)
- [ ] Audio Mixing/Effects
- [ ] Built-in Live Editor Multiplayer using LiteNetLib
- [ ] Built-in UDP Multiplayer using LiteNetLib
- [ ] Built-in VR Support
- [ ] Localization for several different languages

## Setup Instructions
### Normal setup
##### NOTE: BigEngine has no releases yet.
To start using BigEngine:
- Go to the Releases tab
- Download the latest .zip with your OS's name on it
- Extract it
- Open up the installer
- Choose your desired features
- Start creating!

### Cloning/Compiling
I made this engine entirely using Visual Studio 2026, so it's recommended that you use that.
<br>
Using Visual Studio 2026, simply:
- Go to Git > Clone Repository,
- Paste the link in the "Repository location" box,
- and click "Clone".

Then you can publish as normal.

---

### Final note
This project was developed by a self-taught amateur. Expect bad code or (relatively) incorrect information.<br>
If you'd like to contribute, feel free! \:)
