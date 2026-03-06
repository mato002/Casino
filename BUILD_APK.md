# Building Casino Bot APK

This guide explains how to build an Android APK for your Casino Bot using the WebView wrapper approach.

## Prerequisites

1. **Java Development Kit (JDK)** - Version 8 or higher
2. **Android SDK** - Install Android Studio or Android SDK command line tools
3. **Set ANDROID_HOME environment variable** to point to your Android SDK location

## Project Structure

The Android project is located in the `android/` directory:

```
android/
├── app/
│   ├── src/main/
│   │   ├── java/com/casinobot/
│   │   │   └── MainActivity.java          # Main WebView activity
│   │   ├── res/
│   │   │   ├── layout/
│   │   │   │   └── activity_main.xml      # UI layout
│   │   │   └── values/
│   │   │       ├── strings.xml            # App strings
│   │   │       └── styles.xml             # App styles
│   │   └── AndroidManifest.xml           # App manifest
│   └── build.gradle                      # App-level build configuration
├── build.gradle                           # Project-level build configuration
├── gradle.properties                     # Gradle properties
├── settings.gradle                        # Gradle settings
└── gradlew.bat                           # Gradle wrapper (Windows)
```

## Building the APK

### Method 1: Using Command Line (Recommended)

1. **Open Command Prompt** in the `android/` directory:
   ```cmd
   cd c:\casino_bot\android
   ```

2. **Build Debug APK**:
   ```cmd
   gradlew assembleDebug
   ```

3. **Build Release APK** (for distribution):
   ```cmd
   gradlew assembleRelease
   ```

### Method 2: Using Android Studio

1. Open Android Studio
2. Click "Open an existing Android Studio project"
3. Select the `android/` directory
4. Wait for Gradle sync to complete
5. Go to Build → Build Bundle(s)/APK(s) → Build APK(s)

## APK Location

After building, the APK will be located at:
- **Debug**: `android/app/build/outputs/apk/debug/app-debug.apk`
- **Release**: `android/app/build/outputs/apk/release/app-release.apk`

## Configuration

### Server URL Configuration

The app connects to your Flask server by default at `http://localhost:5000`. To change this:

1. Open `android/app/src/main/java/com/casinobot/MainActivity.java`
2. Modify the `DEFAULT_URL` and `FALLBACK_URL` constants:
   ```java
   private static final String DEFAULT_URL = "http://your-server-ip:5000";
   private static final String FALLBACK_URL = "https://your-deployed-app-url.com";
   ```

### App Icon and Name

1. Replace the default app icon in `android/app/src/main/res/mipmap/`
2. Modify app name in `android/app/src/main/res/values/strings.xml`

## Running the Bot Server

For the APK to work, your Flask server must be running:

1. **Start the Flask server**:
   ```cmd
   cd c:\casino_bot
   python web_interface.py
   ```

2. **Make sure the server is accessible** from your Android device:
   - For local testing: Use your computer's IP address instead of localhost
   - For production: Deploy to a web server

## Network Configuration

### Local Network Testing

1. Find your computer's IP address:
   ```cmd
   ipconfig
   ```

2. Update the URL in MainActivity.java to use your IP:
   ```java
   private static final String DEFAULT_URL = "http://192.168.1.100:5000";
   ```

3. Ensure your firewall allows connections on port 5000

### Production Deployment

1. Deploy your Flask app to a web server (Heroku, PythonAnywhere, etc.)
2. Update the URL in MainActivity.java to your deployed URL
3. Build the release APK

## Features

- **WebView wrapper** for your existing Flask web interface
- **Real-time updates** via WebSocket (SocketIO)
- **Offline handling** with fallback URLs
- **Network connectivity** checking
- **Loading indicators** and error handling
- **Portrait orientation** lock
- **Android permissions** for internet access

## Troubleshooting

### Common Issues

1. **"Connection refused" error**:
   - Ensure Flask server is running
   - Check firewall settings
   - Verify IP address and port

2. **"Page not found" error**:
   - Verify the URL in MainActivity.java
   - Check if the Flask app is accessible via browser

3. **Build errors**:
   - Ensure Android SDK is properly installed
   - Check ANDROID_HOME environment variable
   - Update Gradle and Android build tools

### Debugging

1. **Enable USB debugging** on your Android device
2. **Connect device** and run:
   ```cmd
   gradlew installDebug
   ```
3. **Monitor logs** with Android Studio's Logcat

## Next Steps

1. **Test the APK** on an Android device
2. **Deploy Flask server** to a production environment
3. **Customize the app** icon and branding
4. **Add additional features** like push notifications

## Security Notes

- The app uses `android:usesCleartextTraffic="true"` for HTTP connections
- For production, use HTTPS and remove this flag
- Consider adding authentication to your Flask app
- Implement proper error handling and user feedback
