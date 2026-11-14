#!/bin/sh
# Configure (first time) and build the bg3 core + mod-dnd into ../server
ROOT=/c/dev/bg3-wow
if [ ! -f "$ROOT/build/CMakeCache.txt" ]; then
  cmake -S "$ROOT/azerothcore" -B "$ROOT/build" -G "Visual Studio 17 2022" -A x64 \
    -DCMAKE_INSTALL_PREFIX="C:/dev/bg3-wow/server" \
    -DBOOST_ROOT="C:/local/boost_1_87_0" \
    -DMYSQL_INCLUDE_DIR="C:/dev/wotlk-server/mysql/include" \
    -DMYSQL_LIBRARY="C:/dev/wotlk-server/mysql/lib/libmysql.lib" \
    -DMYSQL_EXECUTABLE="C:/dev/wotlk-server/mysql/bin/mysql.exe" \
    -DOPENSSL_ROOT_DIR="C:/Program Files/OpenSSL-Win64" \
    -DSCRIPTS=static -DMODULES=static -DAPPS_BUILD=all -DTOOLS_BUILD=none -DBUILD_TESTING=OFF \
    > "$ROOT/logs/cmake-configure.log" 2>&1 || { echo CONFIGURE FAILED; exit 1; }
else
  cmake "$ROOT/build" > "$ROOT/logs/cmake-configure.log" 2>&1 || { echo RECONFIGURE FAILED; exit 1; }
fi
cmake --build "$ROOT/build" --config Release --parallel -- -m -nologo -v:minimal > "$ROOT/logs/build.log" 2>&1 || { echo BUILD FAILED; grep -E "error" "$ROOT/logs/build.log" | head -40; exit 1; }
cmake --install "$ROOT/build" --config Release >> "$ROOT/logs/build.log" 2>&1
echo BUILD OK
