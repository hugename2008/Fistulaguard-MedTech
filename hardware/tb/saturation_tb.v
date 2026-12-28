`timescale 1ns/1ps

module saturation_tb;

    reg signed [23:0] data_in;
    wire signed [15:0] data_out;

    integer errors;

    saturation uut (
        .data_in(data_in),
        .data_out(data_out)
    );

    initial begin
        errors = 0;

        // Test 1: Positive value
        data_in = 24'sd12000;
        #10;
        if (data_out !== 16'sd12000) begin
            $display("FAIL: Positive value");
            errors = errors + 1;
        end else
            $display("PASS: Positive value");

        // Test 2: Negative value
        data_in = -24'sd12000;
        #10;
        if (data_out !== -16'sd12000) begin
            $display("FAIL: Negative value");
            errors = errors + 1;
        end else
            $display("PASS: Negative value");

        // Test 3: Positive saturation
        data_in = 24'sd50000;
        #10;
        if (data_out !== 16'sd32767) begin
            $display("FAIL: Positive saturation");
            errors = errors + 1;
        end else
            $display("PASS: Positive saturation");

        // Test 4: Negative saturation
        data_in = -24'sd50000;
        #10;
        if (data_out !== -16'sd32768) begin
            $display("FAIL: Negative saturation");
            errors = errors + 1;
        end else
            $display("PASS: Negative saturation");

        // Test 5: Maximum boundary
        data_in = 24'sd32767;
        #10;
        if (data_out !== 16'sd32767) begin
            $display("FAIL: Maximum boundary");
            errors = errors + 1;
        end else
            $display("PASS: Maximum boundary");

        // Test 6: Minimum boundary
        data_in = -24'sd32768;
        #10;
        if (data_out !== -16'sd32768) begin
            $display("FAIL: Minimum boundary");
            errors = errors + 1;
        end else
            $display("PASS: Minimum boundary");

        $display("----------------------------");
        $display("Total errors: %0d", errors);

        if (errors == 0)
            $display("ALL TESTS PASSED");
        else
            $display("SOME TESTS FAILED");

        $finish;
    end

endmodule
