// "Spherize Distortion" by Lucian Stanculescu - 2019
// Free to use, credit if you want/can.

#version 330

in vec2 fragTexCoord;

out vec4 fragColor;

uniform sampler2D texture0;
uniform vec4 colDiffuse;
uniform float time;

const int iResolutionX = 1280;
const int iResolutionY = 720;

void main()
{
    vec2 hRes = vec2(iResolutionX, iResolutionY) * 0.5;
    vec2 xy = fragTexCoord * vec2(iResolutionX, iResolutionY) - hRes;
    // "f" controls the distortion - small f = big distortion
    float f = hRes.x * 0.1;
    float R2 = dot(hRes, hRes);
    float z = sqrt(R2 - dot(xy, xy));
    z /= f + z;
    xy -= xy * z;
    xy += hRes;
    vec4 tex = texture(texture0, xy / vec2(iResolutionX, iResolutionY));

    fragColor = tex;
}