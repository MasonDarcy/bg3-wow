#!/bin/sh
# Configure (first time) and build the bg3 core + mod-dnd into ../server
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
# this PC's MySQL / Boost / OpenSSL: local.json via tools/hostenv.py (Mason's PC: the defaults)
# stop if hostenv fails: configuring with empty paths leaves a CMakeCache that every later run reuses (2026-12-01)
HOSTENV="$(python "$ROOT/tools/hostenv.py" --sh)" || { echo "tools/hostenv.py failed (local.json?)"; exit 1; }
eval "$HOSTENV"
if [ ! -f "$ROOT/build/CMakeCache.txt" ]; then
  cmake -S "$ROOT/azerothcore" -B "$ROOT/build" -G "Visual Studio 17 2022" -A x64 \
    -DCMAKE_INSTALL_PREFIX="$BG3_ROOT/server" \
    -DBOOST_ROOT="$BG3_BOOST_ROOT" \
    -DMYSQL_INCLUDE_DIR="$BG3_MYSQL_DIR/include" \
    -DMYSQL_LIBRARY="$BG3_MYSQL_DIR/lib/libmysql.lib" \
    -DMYSQL_EXECUTABLE="$BG3_MYSQL_DIR/bin/mysql.exe" \
    -DOPENSSL_ROOT_DIR="$BG3_OPENSSL_ROOT" \
    -DSCRIPTS=static -DMODULES=static -DAPPS_BUILD=all -DTOOLS_BUILD=none -DBUILD_TESTING=OFF \
    > "$ROOT/logs/cmake-configure.log" 2>&1 || { echo CONFIGURE FAILED; exit 1; }
else
  cmake "$ROOT/build" > "$ROOT/logs/cmake-configure.log" 2>&1 || { echo RECONFIGURE FAILED; exit 1; }
fi
cmake --build "$ROOT/build" --config Release --parallel -- -m -nologo -v:minimal > "$ROOT/logs/build.log" 2>&1 || { echo BUILD FAILED; grep -E "error" "$ROOT/logs/build.log" | head -40; exit 1; }
cmake --install "$ROOT/build" --config Release >> "$ROOT/logs/build.log" 2>&1
echo BUILD OK
