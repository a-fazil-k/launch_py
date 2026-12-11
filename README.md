# İki Kaplumbağa Launch Dosyası (`launch_py`)

`kt1` ve `kt2` namespace'leri altında iki `turtlesim_node` simülatörünü ve farklı parametrelerle çalışan iki `daire_param` düğümünü başlatan ROS 2 paketi.

## Derleme

```bash
cd ~/ros2_ws
colcon build --packages-select launch_py
source ~/ros2_ws/install/setup.bash
