FROM ubuntu:24.04

ARG version=4.2.9

RUN apt update
RUN apt install -y software-properties-common
RUN add-apt-repository ppa:deadsnakes/ppa
RUN apt -y upgrade
RUN apt install -y make gcc build-essential libgtk-3-dev wget git
RUN apt install -y python3.9-dev python3.9-venv python3-pip openjdk-11-jdk-headless default-libmysqlclient-dev libnotify-dev libsdl2-dev libwebkit2gtk-4.1-0

ENV JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64
ENV VIRTUAL_ENV=/opt/venv
RUN python3.9 -m venv $VIRTUAL_ENV
ENV PATH="$VIRTUAL_ENV/bin:$PATH"
RUN pip install --upgrade pip
RUN pip install wheel cython numpy attrdict

RUN pip install  -f https://extras.wxpython.org/wxPython4/extras/linux/gtk3/ubuntu-24.04 wxPython==4.2.3

RUN pip install "setuptools<60" "cython<3" scipy==1.9.0 "pywavelets<1.6" contourpy==1.1.1 
RUN pip install --no-build-isolation scikit-image==0.18.3 scikit-learn==0.24.2
RUN pip install --no-build-isolation python-javabridge
RUN pip install cellprofiler==$version

WORKDIR /usr/local/src
ENTRYPOINT ["cellprofiler"]

CMD ["--run", "--run-headless", "--help"]
