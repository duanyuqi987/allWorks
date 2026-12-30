FROM ubuntu@sha256:0a9887931b0e38af2e3487ed39e29436b0535c4f3f52e57745baaf79d1898956
RUN --mount=type=secret,id=allworks_apt_ca,mode=0444 sed -i 's|http://archive.ubuntu.com|https://archive.ubuntu.com|g; s|http://security.ubuntu.com|https://security.ubuntu.com|g' /etc/apt/sources.list \
    && apt-get -o Acquire::https::CaInfo=/run/secrets/allworks_apt_ca -o Acquire::Retries=2 update \
    && DEBIAN_FRONTEND=noninteractive apt-get -o Acquire::https::CaInfo=/run/secrets/allworks_apt_ca install -y --no-install-recommends \
       build-essential cmake pkg-config ros-core-dev python3-catkin-pkg \
       libeigen3-dev libnlopt-cxx-dev libarmadillo-dev libpcl-ros-dev \
       libcv-bridge-dev libimage-transport-dev libtf-dev libtf2-eigen-dev \
       libroslib-dev liburdf-dev librviz-dev libdynamic-reconfigure-config-init-mutex-dev \
    && ln -s /usr/include/nlopt.hpp /usr/local/include/nlopt.hpp \
    && ln -s /usr/lib/x86_64-linux-gnu/libnlopt.so /usr/local/lib/libnlopt.so \
    && apt-get clean
