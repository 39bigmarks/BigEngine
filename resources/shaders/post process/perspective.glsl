#version 330

in vec2 fragTexCoord;
out vec4 finalColor;

uniform sampler2D texture0;
uniform sampler2D office;

uniform float difference = 2;

const float PI = 3.14159265;

void main()
{
	vec2 xy = fragTexCoord;
	float diff = (difference-sin(xy.x*PI)*difference)+1.0; // sine of x coord offset
	xy.y = (0.5-(1.0/(2*diff))) + xy.y / diff; // vertical stretch + centering
	//xy.y = 1.0 - xy.y;
	vec3 color = texture(texture0, fragTexCoord).rgb;
	
	finalColor = vec4(color, 1.0);
}