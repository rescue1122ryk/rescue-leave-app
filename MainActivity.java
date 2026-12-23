package com.rescue1122.leave;

import android.content.Intent;
import android.os.Bundle;
import android.webkit.JavascriptInterface;
import com.getcapacitor.BridgeActivity;

// Tells the web page which icon (Leave, Short Leave, EC Saver, Notices) was tapped.
public class MainActivity extends BridgeActivity {
    private volatile String target = "";

    @Override
    public void onCreate(Bundle saved) {
        super.onCreate(saved);
        if (saved == null) read(getIntent());
        getBridge().getWebView().addJavascriptInterface(new Object() {
            @JavascriptInterface
            public String take() {
                String t = target;
                target = "";
                return t;
            }
        }, "Launch");
    }

    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        read(intent);
        getBridge().getWebView().post(() ->
            getBridge().getWebView().evaluateJavascript("window.runLaunch && runLaunch()", null));
    }

    private void read(Intent intent) {
        if (intent == null || intent.getComponent() == null) return;
        String name = intent.getComponent().getClassName();
        if (name.endsWith(".OpenLeave")) target = "leave";
        else if (name.endsWith(".OpenShort")) target = "short";
        else if (name.endsWith(".OpenEc")) target = "ec";
        else if (name.endsWith(".OpenNotices")) target = "notices";
    }
}
