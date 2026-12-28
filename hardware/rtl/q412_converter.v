module q412_converter (
    input  wire signed [23:0] data_in,
    output reg  signed [15:0] data_out
);

    reg signed [24:0] extended_input;
    reg        [24:0] magnitude;
    reg        [24:0] rounded_magnitude;
    reg signed [24:0] scaled_value;

    always @(*) begin

        // Extend input to 25 bits before negation.
        extended_input = {data_in[23], data_in};

        // Calculate absolute magnitude safely.
        if (extended_input < 0)
            magnitude = -extended_input;
        else
            magnitude = extended_input;

        // Round magnitude to nearest integer.
        // Halfway cases are rounded away from zero.
        rounded_magnitude = (magnitude + 25'd8) >> 4;

        // Restore the original sign.
        if (extended_input < 0)
            scaled_value = -$signed(rounded_magnitude);
        else
            scaled_value = $signed(rounded_magnitude);

        // Saturate to signed 16-bit output range.
        if (scaled_value > 25'sd32767)
            data_out = 16'sd32767;
        else if (scaled_value < -25'sd32768)
            data_out = -16'sd32768;
        else
            data_out = scaled_value[15:0];

    end

endmodule
