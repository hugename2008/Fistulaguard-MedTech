`timescale 1ns/1ps

module rms_accumulator_tb;

    reg clk;
    reg reset;
    reg start;
    reg signed [15:0] sample_in;

    wire done;
    wire [31:0] mean_square;

    integer i;
    integer errors;

    rms_accumulator uut (
        .clk(clk),
        .reset(reset),
        .start(start),
        .sample_in(sample_in),
        .done(done),
        .mean_square(mean_square)
    );

    always #5 clk = ~clk;

    initial begin
        clk = 0;
        reset = 1;
        start = 0;
        sample_in = 0;
        errors = 0;

        // Initial reset
        #10;
        reset = 0;

        // TEST 1: Sixteen samples of value 100
        for (i = 0; i < 16; i = i + 1) begin
            @(negedge clk);
            sample_in = 100;
            start = 1;
        end

        @(negedge clk);
        start = 0;

        wait(done);

        if (mean_square == 32'd10000)
            $display("PASS: Constant positive samples");
        else begin
            $display("FAIL: Expected 10000, got %d", mean_square);
            errors = errors + 1;
        end

        // TEST 2: Sixteen zero samples
        @(negedge clk);
        reset = 1;

        @(negedge clk);
        reset = 0;

        for (i = 0; i < 16; i = i + 1) begin
            @(negedge clk);
            sample_in = 0;
            start = 1;
        end

        @(negedge clk);
        start = 0;

        wait(done);

        if (mean_square == 32'd0)
            $display("PASS: Zero samples");
        else begin
            $display("FAIL: Expected 0, got %d", mean_square);
            errors = errors + 1;
        end

        // TEST 3: Sixteen maximum positive samples
        @(negedge clk);
        reset = 1;

        @(negedge clk);
        reset = 0;

        for (i = 0; i < 16; i = i + 1) begin
            @(negedge clk);
            sample_in = 32767;
            start = 1;
        end

        @(negedge clk);
        start = 0;

        wait(done);

        if (mean_square == 32'd1073676289)
            $display("PASS: Maximum positive samples");
        else begin
            $display("FAIL: Expected 1073676289, got %d",
                     mean_square);
            errors = errors + 1;
        end

        // Final results
        $display("--------------------------------");
        $display("Total tests: 3");
        $display("Total errors: %0d", errors);

        if (errors == 0)
            $display("ALL TESTS PASSED");
        else
            $display("TESTS FAILED");

        $finish;
    end

    // Simulation timeout
    initial begin
        #5000;
        $display("ERROR: Simulation timeout");
        $finish;
    end

endmodule
