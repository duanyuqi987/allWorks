package org.allworks.course.counter;

import android.app.Activity;
import android.os.Bundle;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.TextView;

public class CounterActivity extends Activity {
    private int count;

    // Display a local-only counter for the emulator interaction test.
    @Override
    public void onCreate(Bundle state) {
        super.onCreate(state);
        LinearLayout content = new LinearLayout(this);
        content.setOrientation(LinearLayout.VERTICAL);
        content.setPadding(24, 48, 24, 24);
        TextView value = new TextView(this);
        value.setTextSize(28);
        value.setText("Course count 0");
        Button increment = new Button(this);
        increment.setText("Increase count");
        increment.setOnClickListener(button -> value.setText("Course count " + ++count));
        content.addView(value);
        content.addView(increment);
        setContentView(content);
    }
}
