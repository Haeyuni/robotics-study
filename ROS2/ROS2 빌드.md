# ROS2 빌드 간단요약!!

> 추후 헷갈릴 것 같아서 컨닝용으로 정리해둡니다!
```ros2
cd ~/ros2_ws

rosdep install -i --from-path src --rosdistro jazzy -y
colcon build
source install/setup.bash
```
> `rosdep install -i --from-path src --rosdistro jazzy -y`는 생소할 수도 있는데  
> `package.xml`에 적힌 의존성을 기준으로 필요한 시스템 패키지를 자동으로 찾아 설치해주는 편리한 도구입니다!  
> 보통 경로는 `src`에서 안 바꾸니 상관없으나 여기서 알아둬야 할 옵션은 `rosdistro jazzy`입니다!  
> ROS2 버전 -> `Ubuntu 22.04`: humble, `Ubuntu 24.04`: jazzy  
> 추가로 `Ubuntu 20.04`: foxy 는 지원이 종료됐습니다..(배울 때마다 버전이 달라지네요 ㅋㅋㅋㅋㅋ)