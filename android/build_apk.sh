#!/bin/zsh
# Builds android/out/cahier.apk from ../cahier_de_francais.html (no Gradle needed).
set -e
cd "$(dirname "$0")"
export JAVA_HOME=/opt/homebrew/opt/openjdk@17/libexec/openjdk.jdk/Contents/Home
export PATH=$JAVA_HOME/bin:$PATH
SDK=/opt/homebrew/share/android-commandlinetools
BT=$SDK/build-tools/34.0.0
JAR=$SDK/platforms/android-34/android.jar
VCODE=$(date +%y%m%d%H)
VNAME=$(date +%Y.%m.%d)
rm -rf build && mkdir -p build/gen build/classes build/dex out
python3 -I ../src/wrap.py ../cahier_de_francais.html assets/index.html
$BT/aapt2 compile --dir res -o build/res.zip
$BT/aapt2 link -o build/base.apk -I $JAR --manifest AndroidManifest.xml --min-sdk-version 24 --target-sdk-version 34 \
  --version-code $VCODE --version-name $VNAME -A assets --java build/gen build/res.zip
javac -nowarn -source 8 -target 8 -bootclasspath $JAR -d build/classes $(find src build/gen -name '*.java') 2>&1 | grep -v -E 'warning|^Note' || true
$BT/d8 --lib $JAR --min-api 24 --output build/dex $(find build/classes -name '*.class')
cp build/base.apk build/unsigned.apk
(cd build/dex && zip -q -u ../unsigned.apk classes.dex)
$BT/zipalign -p -f 4 build/unsigned.apk build/aligned.apk
if [ ! -f release.keystore ]; then
  PW=$(openssl rand -hex 16); printf "%s\n%s\n" "$PW" "$PW" > keystore.pass; chmod 600 keystore.pass
  keytool -genkeypair -keystore release.keystore -alias cahier -keyalg RSA -keysize 2048 -validity 10000 \
    -storepass "$PW" -keypass "$PW" -dname "CN=Cahier de francais, O=yepmdg" >/dev/null 2>&1
fi
$BT/apksigner sign --ks release.keystore --ks-key-alias cahier --ks-pass file:keystore.pass --key-pass file:keystore.pass --out out/cahier.apk build/aligned.apk
$BT/apksigner verify out/cahier.apk
echo "built out/cahier.apk version $VNAME ($VCODE), $(du -h out/cahier.apk | cut -f1)"
